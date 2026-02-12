import streamlit as st

from st_ui_kit import row, text_input_action

from contextlib import contextmanager


LIVE_WIDGET_SOURCE = """import streamlit as st
from st_ui_kit import text_input_action

result = text_input_action(
    label=\"Action Input\",
    value=st.session_state._tia_value,
    placeholder=placeholder,
    icon=icon,
    icon_kind=icon_kind,
    icon_position=icon_position,
    trigger_keys=trigger_keys,
    key=\"tia_test\",
    on_click=on_action,
    disabled=disabled,
)
"""


COPY_PASTE_EXAMPLE_SOURCE = """from st_ui_kit import text_input_action

result = text_input_action(
    label=\"Search\",
    icon=\"search\",
    trigger_keys=[\"Enter\", \"Meta+Enter\"],
    key=\"search\",
    on_click=on_search,
)

st.write(result.value, result.clicked)
"""


COMMON_MATERIAL_ICONS = [
    "search",
    "send",
    "add",
    "edit",
    "delete",
    "close",
    "check",
    "arrow_forward",
    "arrow_back",
    "download",
    "upload",
    "refresh",
    "settings",
    "info",
    "help",
    "warning",
    "visibility",
    "visibility_off",
]


def _source(title: str, code: str) -> None:
    with st.expander(title):
        st.code(code.strip() + "\n", language="python")


@contextmanager
def _section(title: str, caption: str | None = None):
    with st.container(border=True):
        st.subheader(title)
        if caption:
            st.caption(caption)
        yield

st.set_page_config(page_title="text_input_action", page_icon="⌨️")

st.title("text_input_action")
st.markdown(
    """
`text_input_action()` renders a text input with an action button.

- Click the icon button to trigger an action.
- Use `trigger_keys` to trigger the same action from the keyboard.
- The return value includes `clicked`, `clicked_count`, `triggered_by`, `trigger_key`.
"""
)

if "_tia_value" not in st.session_state:
    st.session_state._tia_value = ""

if "_tia_last" not in st.session_state:
    st.session_state._tia_last = None


def on_action(value: str):
    st.session_state._tia_last = {
        "value": value,
    }


with st.sidebar:
    st.subheader("Options")

    with st.expander("Input", expanded=True):
        placeholder = st.text_input("placeholder", value="Type and trigger")
        trigger_keys_str = st.text_input(
            "trigger_keys",
            value="Enter,Meta+Enter,Shift+Enter",
        )
        multiline = st.checkbox("multiline", value=False)
        disabled = st.checkbox("disabled", value=False)

    with st.expander("Multiline extras", expanded=False):
        submit_on = st.selectbox(
            "submit_on (preset)",
            ["(auto)", "both", "cmd-enter", "ctrl-enter", "enter"],
            index=0,
        )
        clear_on_submit = st.checkbox("clear_on_submit", value=False)
        auto_grow = st.checkbox("auto_grow", value=False)
        min_height = st.number_input("min_height", min_value=40, value=88, step=4)
        max_height = st.number_input("max_height", min_value=80, value=240, step=8)
        max_chars_input = st.number_input("max_chars (0=off)", min_value=0, value=0, step=50)
        show_counter = st.checkbox("show_counter", value=False)
        helper_text = st.text_input("helper_text", value="")
        footer_variant = st.selectbox("footer_variant", ["outside", "inside"], index=0)
        loading = st.checkbox("loading", value=False)

    with st.expander("Icon", expanded=True):
        icon_placement = st.selectbox("icon_placement", ["inline", "fab", "header"], index=1)
        icon_kind = st.selectbox("icon_kind", ["material", "text", "url"], index=0)
        icon_position = st.selectbox(
            "icon_position",
            ["end", "start"],
            index=0,
            disabled=icon_placement != "inline",
        )

        if icon_kind == "material":
            material_options = COMMON_MATERIAL_ICONS
            try:
                icon = st.selectbox(
                    "material icon",
                    material_options,
                    index=0,
                    accept_new_options=True,
                )
            except TypeError:
                material_options = COMMON_MATERIAL_ICONS + ["Custom..."]
                selected = st.selectbox(
                    "material icon",
                    material_options,
                    index=0,
                )
                if selected == "Custom...":
                    icon = st.text_input("material icon name", value="search")
                else:
                    icon = selected
        elif icon_kind == "text":
            icon = st.text_input("text/emoji", value="🔍")
        else:
            st.caption("Tip: you can paste an image URL or use the sample data URI below.")
            sample_png = (
                "iVBORw0KGgoAAAANSUhEUgAAAA4AAAAOCAYAAAAfSC3RAAAAQ0lEQVQoU2P8z8Dwn4EIwDiqgQGQ"
                "YQYGBgY/DFUoGJgYGE0g0oQGqGQpQqkGg4GJgYgAAK3wG5XQZQWAAAAAElFTkSuQmCC"
            )
            sample_data_uri = f"data:image/png;base64,{sample_png}"
            use_sample = st.checkbox("use sample data URI", value=True)
            icon = st.text_input(
                "image url / data URI",
                value=sample_data_uri if use_sample else "",
            )

trigger_keys = [s.strip() for s in trigger_keys_str.split(",") if s.strip()]

submit_on_value = None if submit_on == "(auto)" else submit_on
max_chars = None if max_chars_input == 0 else int(max_chars_input)
helper_text_value = helper_text or None

st.subheader("Live widget")
st.caption("아이콘 클릭 또는 단축키로 action 트리거")
result = text_input_action(
    label="Action Input",
    value=st.session_state._tia_value,
    placeholder=placeholder,
    icon=icon,
    multiline=multiline,
    min_height=int(min_height) if auto_grow else None,
    max_height=int(max_height) if auto_grow else None,
    auto_grow=auto_grow,
    icon_placement=icon_placement,
    icon_kind=icon_kind,
    icon_position=icon_position,
    submit_on=submit_on_value,
    clear_on_submit=clear_on_submit,
    max_chars=max_chars,
    show_counter=show_counter,
    helper_text=helper_text_value,
    footer_variant=footer_variant,
    loading=loading,
    trigger_keys=trigger_keys,
    key="tia_test",
    on_click=on_action,
    disabled=disabled,
)
# st.session_state._tia_value = result.value


with _section("Result"):
    st.json(
        {
            "value": result.value,
            "clicked": result.clicked,
            "clicked_count": result.clicked_count,
            "triggered_by": result.triggered_by,
            "trigger_key": result.trigger_key,
            "trigger_keys": trigger_keys,
        }
    )

with _section("Last callback"):
    st.json(st.session_state._tia_last)

with _section("Copy/paste example", "최소 사용 예제"):
    st.code(
        """from st_ui_kit import text_input_action\n\nresult = text_input_action(\n    label=\"Search\",\n    icon=\"search\",\n    trigger_keys=[\"Enter\", \"Meta+Enter\"],\n    key=\"search\",\n    on_click=on_search,\n)\n\nst.write(result.value, result.clicked)\n""",
        language="python",
    )


with _section("Sources", "필요할 때만 펼쳐서 확인"):
    _source("Source: Live widget", LIVE_WIDGET_SOURCE)
    _source("Source: Copy/paste example", COPY_PASTE_EXAMPLE_SOURCE)
