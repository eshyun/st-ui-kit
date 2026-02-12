from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

import streamlit as st
import streamlit.components.v1 as components

_component_func = components.declare_component(
    "text_input_action_v1",
    path=str((Path(__file__).parent / "frontend" / "text_input_action").resolve()),
)


@dataclass(frozen=True, slots=True)
class TextInputActionResult:
    value: str
    clicked: bool
    clicked_count: int
    triggered_by: str | None
    trigger_key: str | None


def text_input_action(
    label: str | None = None,
    value: str = "",
    placeholder: str = "",
    icon: str = "search",
    *,
    multiline: bool = False,
    height: int | None = None,
    min_height: int | None = None,
    max_height: int | None = None,
    auto_grow: bool = False,
    icon_kind: str = "material",
    icon_position: str = "end",
    icon_placement: str | None = None,
    submit_on: str | None = None,
    clear_on_submit: bool = False,
    max_chars: int | None = None,
    show_counter: bool = False,
    helper_text: str | None = None,
    footer_variant: str = "outside",
    loading: bool = False,
    trigger_keys: list[str] | None = None,
    key: str | None = None,
    on_click: Callable[..., Any] | None = None,
    args: tuple[Any, ...] | None = None,
    kwargs: dict[str, Any] | None = None,
    pass_value_to_on_click: bool = True,
    emit_on_input: bool = False,
    input_debounce_ms: int | None = None,
    disabled: bool = False,
) -> TextInputActionResult:
    if args is None:
        args = ()
    if kwargs is None:
        kwargs = {}

    if icon_placement is None:
        icon_placement = "fab" if multiline else "inline"

    footer_variant_norm = footer_variant.strip().lower().replace("_", "-")
    if footer_variant_norm not in ("outside", "inside"):
        raise ValueError("Unsupported footer_variant. Use outside or inside.")
    if not multiline:
        footer_variant_norm = "outside"

    if trigger_keys is None:
        if submit_on is not None:
            preset = submit_on.strip().lower().replace("_", "-")
            if preset in ("cmd-enter", "meta-enter"):
                trigger_keys = ["Meta+Enter"]
            elif preset in ("ctrl-enter", "control-enter"):
                trigger_keys = ["Ctrl+Enter"]
            elif preset in ("both", "cmd-ctrl-enter", "meta-ctrl-enter"):
                trigger_keys = ["Meta+Enter", "Ctrl+Enter"]
            elif preset in ("enter",):
                trigger_keys = ["Enter"]
            else:
                raise ValueError("Unsupported submit_on. Use cmd-enter, ctrl-enter, both, enter.")
        elif multiline:
            trigger_keys = ["Meta+Enter", "Ctrl+Enter"]

    component_value = _component_func(
        label=label,
        value=value,
        placeholder=placeholder,
        icon=icon,
        multiline=multiline,
        height=height,
        min_height=min_height,
        max_height=max_height,
        auto_grow=auto_grow,
        icon_kind=icon_kind,
        icon_position=icon_position,
        icon_placement=icon_placement,
        max_chars=max_chars,
        show_counter=show_counter,
        helper_text=helper_text,
        footer_variant=footer_variant_norm,
        loading=loading,
        trigger_keys=trigger_keys,
        triggerKeys=trigger_keys,
        emit_on_input=emit_on_input,
        input_debounce_ms=input_debounce_ms,
        disabled=disabled or loading,
        key=key,
        default={"text": value, "clicked": 0},
    )

    if not isinstance(component_value, dict):
        component_value = {"text": value, "clicked": 0}

    text = component_value.get("text", value)
    clicked_count = int(component_value.get("clicked", 0) or 0)
    triggered = False
    triggered_by: str | None = None
    trigger_key: str | None = None

    if key is not None:
        click_state_key = f"{key}__text_input_action_clicked"
        prev_clicked = int(st.session_state.get(click_state_key, 0) or 0)

        triggered = clicked_count > prev_clicked

        if triggered:
            triggered_by = component_value.get("triggered_by")
            trigger_key = component_value.get("trigger_key")

        if triggered and on_click is not None:
            if pass_value_to_on_click:
                on_click(text, *args, **kwargs)
            else:
                on_click(*args, **kwargs)

        st.session_state[click_state_key] = clicked_count

    if clear_on_submit and triggered:
        text = ""

    return TextInputActionResult(
        value=text,
        clicked=triggered,
        clicked_count=clicked_count,
        triggered_by=triggered_by,
        trigger_key=trigger_key,
    )
