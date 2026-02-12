import streamlit as st

from st_ui_kit import row

from contextlib import contextmanager


@contextmanager
def _section(title: str, caption: str | None = None):
    with st.container(border=True):
        st.subheader(title)
        if caption:
            st.caption(caption)
        yield


def _source(title: str, code: str) -> None:
    with st.expander(title):
        st.code(code.strip() + "\n", language="python")

st.set_page_config(page_title="row", page_icon="📐")

st.title("row")
st.markdown(
    """
`row()` is a small helper around `st.columns()`.

- Create columns with `row(n)` or `row([weights...])`
- Place content sequentially with `write()` / `markdown()`
- Use widget proxies like `arow.button()` and `arow.text_input()`
"""
)

with _section("Baseline: st.columns", "Streamlit 기본 `st.columns()` 사용 예시"):
    col1, col2 = st.columns(2)
    col1.write("first")
    col2.write("second")

    _source(
        "Source: Baseline (st.columns)",
        """import streamlit as st

col1, col2 = st.columns(2)
col1.write(\"first\")
col2.write(\"second\")
""",
    )

with _section("Basic usage", "`row()`로 컬럼을 만들고 `write()`를 순서대로 배치"):
    arow = row(2, justify="space-between")
    arow.write("first")
    arow.write("second")

    _source(
        "Source: Basic usage",
        """from st_ui_kit import row

arow = row(2, justify=\"space-between\")
arow.write(\"first\")
arow.write(\"second\")
""",
    )

with _section("Left / right alignment", "`align=[...]`로 컬럼별 텍스트 정렬(좌/우/가운데)"):
    header = row(2, justify="space-between", align=["left", "right"])
    header.write("Title")
    header.write("Status: ready")

    _source(
        "Source: Left / right alignment",
        """from st_ui_kit import row

header = row(2, justify=\"space-between\", align=[\"left\", \"right\"])
header.write(\"Title\")
header.write(\"Status: ready\")
""",
    )

with _section("Left / right buttons", "버튼 같은 위젯은 nested columns로 오른쪽 끝 정렬"):
    btn_row = row(2, justify="space-between")
    with btn_row.col(0):
        st.button("Back")
    with btn_row.col(1):
        _spacer, _btn = st.columns([1, 0.4])
        with _btn:
            st.button("Next")

    _source(
        "Source: Left / right buttons",
        """import streamlit as st
from st_ui_kit import row

btn_row = row(2, justify=\"space-between\")
with btn_row.col(0):
    st.button(\"Back\")
with btn_row.col(1):
    spacer, btn = st.columns([1, 0.4])
    with btn:
        st.button(\"Next\")
""",
    )

with _section("Justify variants", "같은 버튼 3개를 justify 옵션별로 배치해서 간격 차이 비교"):
    st.caption("Each example below renders the same three buttons so you can compare spacing.")

    def _demo(justify: str) -> None:
        with st.container(border=True):
            st.markdown(f"**justify=\"{justify}\"**")
            r = row(3, justify=justify)
            r.button("A", key=f"justify_demo_{justify}_A")
            r.button("B", key=f"justify_demo_{justify}_B")
            r.button("C", key=f"justify_demo_{justify}_C")

    for j in [
        "flex-start",
        "center",
        "flex-end",
        "space-between",
        "space-around",
        "space-evenly",
    ]:
        _demo(j)

    _source(
        "Source: Justify variants",
        """import streamlit as st
from st_ui_kit import row

def demo(justify: str):
    with st.container(border=True):
        st.markdown(f"**justify=\\\"{justify}\\\"**")
        r = row(3, justify=justify)
        r.button("A", key=f"justify_demo_{justify}_A")
        r.button("B", key=f"justify_demo_{justify}_B")
        r.button("C", key=f"justify_demo_{justify}_C")

for j in [
    "flex-start",
    "center",
    "flex-end",
    "space-between",
    "space-around",
    "space-evenly",
]:
    demo(j)
""",
    )

with _section("Using columns directly", "`col(i)`로 원하는 컬럼 컨텍스트를 직접 사용"):
    arow2 = row(2, justify="space-between")
    with arow2.col(0):
        st.button("Left")
    with arow2.col(1):
        st.button("Right")

    _source(
        "Source: Using columns directly",
        """import streamlit as st
from st_ui_kit import row

arow = row(2, justify=\"space-between\")
with arow.col(0):
    st.button(\"Left\")
with arow.col(1):
    st.button(\"Right\")
""",
    )

with _section("Widget proxies", "`arow.button()` / `arow.text_input()`처럼 위젯을 순서대로 배치"):
    arow3 = row(2, justify="space-between", vertical_alignment='bottom')
    name = arow3.text_input("Name")
    clicked = arow3.button("Submit")
    st.write({"name": name, "clicked": clicked})

    _source(
        "Source: Widget proxies",
        """import streamlit as st
from st_ui_kit import row

arow = row(2, justify=\"space-between\")
name = arow.text_input(\"Name\")
clicked = arow.button(\"Submit\")
st.write({\"name\": name, \"clicked\": clicked})
""",
    )
