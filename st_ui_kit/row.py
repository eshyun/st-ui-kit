from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
import html
from typing import Iterator, Sequence

import streamlit as st


@dataclass(slots=True)
class _Slot:
    column: st.delta_generator.DeltaGenerator
    align: str


class Row:
    def __init__(
        self,
        columns: Sequence[st.delta_generator.DeltaGenerator],
        aligns: Sequence[str],
        slot_to_colindex: Sequence[int] | None = None,
    ) -> None:
        self._columns = list(columns)
        if slot_to_colindex is None:
            slot_to_colindex = list(range(len(aligns)))
        self._slot_to_colindex = list(slot_to_colindex)
        self._slots = [_Slot(self._columns[self._slot_to_colindex[i]], aligns[i]) for i in range(len(aligns))]
        self._cursor = 0

    def _next_index(self, index: int | None) -> int:
        if index is None:
            index = self._cursor
            self._cursor = min(self._cursor + 1, len(self._slots))
        return index

    def col(self, index: int) -> st.delta_generator.DeltaGenerator:
        return self._slots[index].column

    @contextmanager
    def slot(self, index: int | None = None) -> Iterator[st.delta_generator.DeltaGenerator]:
        index = self._next_index(index)
        yield self._slots[index].column

    def write(self, *args, index: int | None = None, **kwargs) -> None:
        index = self._next_index(index)

        slot = self._slots[index]
        if slot.align == "right":
            slot.column.markdown(
                f"<div style='text-align:right'>{html.escape(str(args[0]))}</div>",
                unsafe_allow_html=True,
            )
            if len(args) > 1 or kwargs:
                slot.column.write(*args[1:], **kwargs)
        elif slot.align == "center":
            slot.column.markdown(
                f"<div style='text-align:center'>{html.escape(str(args[0]))}</div>",
                unsafe_allow_html=True,
            )
            if len(args) > 1 or kwargs:
                slot.column.write(*args[1:], **kwargs)
        else:
            slot.column.write(*args, **kwargs)

    def markdown(self, body: str, *, index: int | None = None, **kwargs) -> None:
        index = self._next_index(index)

        slot = self._slots[index]
        if slot.align in ("right", "center"):
            ta = slot.align
            slot.column.markdown(
                f"<div style='text-align:{ta}'>{body}</div>",
                unsafe_allow_html=True,
                **kwargs,
            )
        else:
            slot.column.markdown(body, **kwargs)

    def _call_widget(self, method_name: str, *args, index: int | None = None, **kwargs):
        index = self._next_index(index)
        col = self._slots[index].column
        fn = getattr(col, method_name)
        return fn(*args, **kwargs)

    def button(self, label: str, *, index: int | None = None, **kwargs):
        return self._call_widget("button", label, index=index, **kwargs)

    def text_input(self, label: str, *, index: int | None = None, **kwargs):
        return self._call_widget("text_input", label, index=index, **kwargs)

    def checkbox(self, label: str, *, index: int | None = None, **kwargs):
        return self._call_widget("checkbox", label, index=index, **kwargs)

    def selectbox(self, label: str, options, *, index: int | None = None, **kwargs):
        return self._call_widget("selectbox", label, options, index=index, **kwargs)


def row(
    spec: int | Sequence[int],
    *,
    justify: str = "space-between",
    gap: str = "small",
    align: Sequence[str] | None = None,
    vertical_alignment: str = "bottom",
) -> Row:
    if isinstance(spec, int):
        weights = [1] * spec
    else:
        weights = list(spec)

    j = justify.strip().lower().replace("_", "-")
    if j not in (
        "flex-start",
        "start",
        "left",
        "flex-end",
        "end",
        "right",
        "center",
        "space-between",
        "space-around",
        "space-evenly",
    ):
        raise ValueError(
            "Unsupported justify. Use flex-start, flex-end, center, space-between, space-around, space-evenly."
        )

    if align is None:
        aligns = ["left"] * len(weights)
    else:
        if len(align) != len(weights):
            raise ValueError("align length must match number of columns")
        aligns = list(align)

    # Implement justify by inserting spacer columns.
    # Streamlit columns are a fixed-width grid, so we approximate flexbox justify
    # by allocating empty spacer columns between/around item columns.
    spacer = 1.0

    def _normalize_justify(value: str) -> str:
        v = value.strip().lower().replace("_", "-")
        if v in ("start", "left"):
            return "flex-start"
        if v in ("end", "right"):
            return "flex-end"
        return v

    jn = _normalize_justify(j)
    column_weights: list[float] = []
    slot_to_colindex: list[int] = []

    if jn == "flex-start":
        column_weights = [float(w) for w in weights] + [float(sum(weights) or 1)]
        slot_to_colindex = list(range(len(weights)))
    elif jn == "flex-end":
        column_weights = [float(sum(weights) or 1)] + [float(w) for w in weights]
        slot_to_colindex = [i + 1 for i in range(len(weights))]
    elif jn == "center":
        column_weights = [float(sum(weights) or 1)] + [float(w) for w in weights] + [float(sum(weights) or 1)]
        slot_to_colindex = [i + 1 for i in range(len(weights))]
    elif jn == "space-between":
        for i, w in enumerate(weights):
            slot_to_colindex.append(len(column_weights))
            column_weights.append(float(w))
            if i != len(weights) - 1:
                column_weights.append(spacer)
    elif jn == "space-around":
        if weights:
            column_weights.append(spacer / 2)
        for i, w in enumerate(weights):
            slot_to_colindex.append(len(column_weights))
            column_weights.append(float(w))
            if i != len(weights) - 1:
                column_weights.append(spacer)
        if weights:
            column_weights.append(spacer / 2)
    elif jn == "space-evenly":
        if weights:
            column_weights.append(spacer)
        for i, w in enumerate(weights):
            slot_to_colindex.append(len(column_weights))
            column_weights.append(float(w))
            if i != len(weights) - 1:
                column_weights.append(spacer)
        if weights:
            column_weights.append(spacer)
    else:
        # Fallback to the basic behavior.
        column_weights = [float(w) for w in weights]
        slot_to_colindex = list(range(len(weights)))

    cols = st.columns(column_weights, gap=gap, vertical_alignment=vertical_alignment)
    return Row(cols, aligns, slot_to_colindex=slot_to_colindex)
