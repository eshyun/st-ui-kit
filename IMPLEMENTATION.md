# Implementation

## text_input_action

- Python wrapper: `st_ui_kit/text_input_action()` calls `streamlit.components.v1.declare_component(..., path=...)`.
- Frontend: `st_ui_kit/frontend/text_input_action/index.html` (no build step).

### Data contract

The component sends/receives a JSON object:

- `text`: current input value
- `clicked`: monotonically increasing integer incremented on each icon click

Additional trigger metadata returned by the frontend:

- `triggered_by`: `"icon" | "shortcut"`
- `trigger_key`: canonicalized shortcut string (e.g. `Meta+Enter`)

Frontend also accepts arguments:

- `trigger_keys`: list of strings describing keyboard shortcuts that should trigger the click action. Examples: `Enter`, `Shift+Enter`, `Meta+Enter`, `Ctrl+Enter`.

Emission behavior:

- By default, the frontend does not emit component values on each keystroke (to avoid Streamlit reruns).
- If `emit_on_input=True`, the frontend emits the current input value while typing.
- If `input_debounce_ms` is set (and `emit_on_input=True`), the frontend debounces input emission by the given delay.

Layout/behavior:

- `multiline`: when `True`, the frontend uses a `<textarea>`.
- `height`: optional minimum height for textarea.
- `icon_kind`: `material` | `text` | `url`.
- `icon_placement`: `inline` | `fab` | `header`.
  - `fab` means Floating Action Button (overlays the field; multiline = bottom-right, single-line = vertically centered).
- `icon_position`: `start` | `end` (applies only to `icon_placement="inline"`).

Multiline extras (all opt-in):

- `auto_grow`: auto-resize textarea based on content.
- `min_height` / `max_height`: bounds used by auto-grow.
- `max_chars`: sets `maxlength` on input/textarea.
- `show_counter`: show character counter.
- `helper_text`: helper text.
- `footer_variant`: `outside` | `inside` (multiline-only). When `inside`, footer is rendered as an internal bottom bar.
- `loading`: renders a spinner in place of the icon and disables input/button.

Python stores the previous `clicked` value in `st.session_state[f"{key}__text_input_action_clicked"]` and invokes `on_click` when `clicked` increases.

By default (`pass_value_to_on_click=True`), Python calls `on_click(text, *args, **kwargs)`.

If `clear_on_submit=True` and a trigger occurs, Python returns an empty `value` in the `TextInputActionResult`.

### Notes

- The icon uses Google Fonts Material Icons (`<link href="https://fonts.googleapis.com/css2?family=Material+Icons&display=swap" ...>`).
- Input/button styling is implemented with plain CSS inside the component.

## row

- Implemented as a pure-Python helper on top of `st.columns()`.
- Forwards `vertical_alignment` to `st.columns(..., vertical_alignment=...)`.
- Provides a `Row` object with:
  - `col(i)` / `slot(i)` accessors
  - `write()` / `markdown()` with optional per-slot alignment
  - widget proxy methods like `button()`, `text_input()`, `checkbox()`, `selectbox()`
