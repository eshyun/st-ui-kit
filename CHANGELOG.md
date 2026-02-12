# Changelog

## Unreleased

- Added `st_ui_kit.text_input_action()` Streamlit custom component (text input with action icon button).
- Added `st_ui_kit.row()` helper (wrapper around `st.columns()` with widget proxies).
- Added example page: `pages/text-input-action-test.py`.
- Added example page: `pages/row-test.py`.
- Added `multiline` support to `text_input_action()` (textarea).
- Added `icon_placement` to `text_input_action()` (`inline`, `fab` (Floating Action Button), `header`).
- Added multiline extras: `submit_on`, `clear_on_submit`, `auto_grow`, `min_height`, `max_height`, `max_chars`, `show_counter`, `helper_text`, `loading`.
- Added `footer_variant` (`outside`/`inside`, multiline-only) to render helper/counter in an internal bottom bar.
- Refactored `pages/text-input-action-test.py` options UI into sidebar expanders.
- Changed `row()` default `vertical_alignment` to `bottom`.
- Fixed component handshake by including `apiVersion` in frontend messages.
- Fixed component iframe height reporting to prevent zero-height rendering.
- Added keyboard shortcut triggers via `trigger_keys` (e.g. `Enter`, `Meta+Enter`).
- Added `pass_value_to_on_click` option to pass current input value into `on_click`.
- Changed default `pass_value_to_on_click` to `True` (breaking change if `on_click` does not accept a value).
- Changed `text_input_action()` default emission to submit-only to avoid reruns on every keystroke.
- Added `emit_on_input` + `input_debounce_ms` options to optionally emit while typing with debouncing.
