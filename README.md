
## st_ui_kit

`st_ui_kit` is a small collection of Streamlit building blocks:

- `text_input_action()`: text input with an action icon button + keyboard shortcuts.
- `row()`: a lightweight layout helper on top of `st.columns()` with widget proxies.

### Usage

```python
import streamlit as st
from st_ui_kit import row, text_input_action

def on_search(value: str):
    st.write("clicked:", value)

result = text_input_action(
    label="Search",
    value="",
    placeholder="Type and click the icon",
    icon="search",
    trigger_keys=["Enter", "Meta+Enter", "Shift+Enter"],
    key="search_box",
    on_click=on_search,
)

st.write(result.value)

arow = row(2)
name = arow.text_input("Name")
submitted = arow.button("Submit")
st.write({"name": name, "submitted": submitted})
```

### text_input_action options

`text_input_action()` supports both single-line and multi-line (textarea) input.

- **multiline**: when `True`, renders a textarea.
- **icon_placement**: where to render the action button.
  - `"inline"`: inside the input field (left/right controlled by `icon_position`).
  - `"fab"`: Floating Action Button (button overlays the field; multiline = bottom-right, single-line = vertically centered).
  - `"header"`: in the header row (right side of the label).
- **icon_position**: `"start" | "end"` (only meaningful when `icon_placement="inline"`).

Multi-line extras (all opt-in; defaults preserve the existing behavior):

- **submit_on**: preset shortcuts (`"cmd-enter" | "ctrl-enter" | "both" | "enter"`). Used only when `trigger_keys` is not provided.
- **clear_on_submit**: clears the input after a trigger.
- **auto_grow** + **min_height**/**max_height**: auto-resize textarea based on content.
- **max_chars** + **show_counter**: enforce and/or display character count.
- **helper_text**: helper text shown under the field.
- **footer_variant**: `"outside" | "inside"` (multiline-only). When `inside`, helper/counter are shown in a bottom bar inside the widget.
- **loading**: disables the widget and shows a spinner.

Emission / rerun behavior:

- **emit_on_input**: when `True`, the component emits the current value while typing (this causes Streamlit reruns).
- **input_debounce_ms**: optional debounce delay (milliseconds) when `emit_on_input=True`.

### Run the example

```bash
uv run streamlit run main.py

uv run streamlit run pages/text-input-action-test.py

uv run streamlit run pages/row-test.py
```

