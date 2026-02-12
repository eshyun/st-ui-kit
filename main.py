import streamlit as st

from st_ui_kit import row, text_input_action


st.set_page_config(page_title="st_ui_kit", page_icon="🧩", layout="centered")

st.title("st_ui_kit")
st.caption("Streamlit UI helpers + custom components")

st.markdown(
    """
`st_ui_kit` is a small collection of Streamlit building blocks:

- **`text_input_action()`**: text input with an action icon button + keyboard shortcuts.
- **`row()`**: a lightweight layout helper on top of `st.columns()` with widget proxies.

Use the sidebar page navigation to open the demos:

- `pages/text-input-action-test.py`
- `pages/row-test.py`
"""
)

st.divider()
st.subheader("Quick preview")


def _on_preview(value: str):
    st.session_state._preview_last = value


result = text_input_action(
    label="Preview",
    placeholder="Try Enter / Meta+Enter / Shift+Enter",
    icon="⚡",
    icon_kind="text",
    icon_position="end",
    trigger_keys=["Enter", "Meta+Enter", "Shift+Enter"],
    key="st_ui_kit_preview",
    on_click=_on_preview,
)

ar = row(2)
ar.write("clicked")
ar.write(result.clicked)

ar2 = row(2)
ar2.write("value")
ar2.write(result.value)

st.write("last callback:", st.session_state.get("_preview_last"))
