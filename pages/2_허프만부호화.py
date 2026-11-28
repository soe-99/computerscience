import streamlit as st
import keynote_ui as ui

st.set_page_config(
    page_title="03. 허프만 부호화",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

if "huff_step" not in st.session_state:
    st.session_state.huff_step = 0
if "huff_trace" not in st.session_state:
    st.session_state.huff_trace = "ALL"

ui.render_header("03 · 허프만 부호화", "출현 빈도가 높은 문자에 더 짧은 비트 배정하기")

step_labels = ["1. 빈도 정렬", "2. D+B 결합", "3. A+(3) 결합", "4. (6)+O 결합", "5. 0·1 코드 완성"]
step_cols = st.columns(5)
for idx, label in enumerate(step_labels):
    with step_cols[idx]:
        if st.button(
            label,
            key=f"hstep_{idx}",
            width="stretch",
            type="primary" if st.session_state.huff_step == idx else "secondary",
        ):
            st.session_state.huff_step = idx
            if idx != 4:
                st.session_state.huff_trace = "ALL"
            st.rerun()

st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)

col1, col2 = st.columns([1.28, 1], gap="large")
s = st.session_state.huff_step
tr = st.session_state.huff_trace

with col1:
    step_desc = [
        "출현 빈도 내림차순으로 정렬합니다: O(4), A(3), D(2), B(1)",
        "빈도가 가장 작은 두 문자 D(2)와 B(1)를 결합해 노드 3을 만듭니다. (왼쪽 큰 값)",
        "남은 노드 중 작은 A(3)과 3을 결합해 노드 6을 만듭니다. 이제 6이 O(4)보다 큽니다.",
        "내림차순 기준으로 왼쪽에 6, 오른쪽에 O(4)를 두고 결합해 루트 10을 완성합니다.",
        "루트에서 내려오며 왼쪽 가지에 0, 오른쪽 가지에 1을 부여합니다. 아래 문자를 눌러 경로를 확인하세요.",
    ]
    tone = "callout-blue" if s == 4 else "callout-neutral"
    st.markdown(
        f'<div class="callout {tone}" style="margin-top:0; margin-bottom:12px;"><b>Step {s+1}.</b> {step_desc[s]}</div>',
        unsafe_allow_html=True,
    )

    g_style = (
        'graph [bgcolor="transparent", ordering="out", pad="0.18", nodesep="0.55", ranksep="0.52"]; '
        'node [shape=circle, style="filled", fillcolor="#F3F4F6", color="#9CA3AF", '
        'fontcolor="#111827", penwidth=1.8, fontname="Pretendard, Malgun Gothic", fontsize=17]; '
        'edge [color="#94A3B8", fontcolor="#1E40AF", fontname="Pretendard, Malgun Gothic", fontsize=17, penwidth=1.8, arrowhead=none];'
    )
    n_o = 'O [label="O (4)", shape=box, style="rounded,filled", fillcolor="#ECFDF5", color="#10B981", fontcolor="#047857"];'
    n_a = 'A [label="A (3)", shape=box, style="rounded,filled", fillcolor="#EFF6FF", color="#3B82F6", fontcolor="#1D4ED8"];'
    n_d = 'D [label="D (2)", shape=box, style="rounded,filled", fillcolor="#EEF2FF", color="#6366F1", fontcolor="#4338CA"];'
    n_b = 'B [label="B (1)", shape=box, style="rounded,filled", fillcolor="#FFF1F2", color="#F43F5E", fontcolor="#BE123C"];'

    if s == 0:
        dot = f"digraph {{ {g_style} {n_o} {n_a} {n_d} {n_b} {{ rank=same; O; A; D; B; }} }}"
    elif s == 1:
        dot = (
            f"digraph {{ {g_style} {n_o} {n_a} {n_d} {n_b} "
            'N3 [label="3", fillcolor="#DBEAFE", color="#2563EB", fontcolor="#1E40AF"]; '
            "N3 -> D; N3 -> B; { rank=same; O; A; N3; } }"
        )
    elif s == 2:
        dot = (
            f"digraph {{ {g_style} {n_o} {n_a} {n_d} {n_b} "
            'N3 [label="3"]; N6 [label="6", fillcolor="#DBEAFE", color="#2563EB", fontcolor="#1E40AF"]; '
            "N6 -> A; N6 -> N3; N3 -> D; N3 -> B; { rank=same; N6; O; } }"
        )
    elif s == 3:
        dot = (
            f"digraph {{ {g_style} {n_o} {n_a} {n_d} {n_b} "
            'N3 [label="3"]; N6 [label="6"]; '
            'N10 [label="10", fillcolor="#111827", color="#111827", fontcolor="#FFFFFF"]; '
            "N10 -> N6; N10 -> O; N6 -> A; N6 -> N3; N3 -> D; N3 -> B; }"
        )
    else:
        def e_attr(edge_key, bit):
            hl = {
                "O": {"10-O"},
                "A": {"10-6", "6-A"},
                "D": {"10-6", "6-3", "3-D"},
                "B": {"10-6", "6-3", "3-B"},
            }.get(tr, set())
            if edge_key in hl:
                return f'[label=" {bit}", color="#2563EB", penwidth=3.2, fontcolor="#2563EB"]'
            return f'[label=" {bit}"]'

        dot = (
            f"digraph {{ {g_style} {n_o} {n_a} {n_d} {n_b} "
            'N3 [label="3"]; N6 [label="6"]; '
            'N10 [label="10", fillcolor="#111827", color="#111827", fontcolor="#FFFFFF"]; '
            f'N10 -> N6 {e_attr("10-6", "0")}; N10 -> O {e_attr("10-O", "1")}; '
            f'N6 -> A {e_attr("6-A", "0")}; N6 -> N3 {e_attr("6-3", "1")}; '
            f'N3 -> D {e_attr("3-D", "0")}; N3 -> B {e_attr("3-B", "1")}; }}'
        )

    st.graphviz_chart(dot, width="stretch")

    if s == 4:
        tc = st.columns(5)
        for idx, opt in enumerate(["ALL", "O", "A", "D", "B"]):
            with tc[idx]:
                if st.button(
                    "전체" if opt == "ALL" else f"{opt} 경로",
                    key=f"tr_{opt}",
                    width="stretch",
                    type="primary" if tr == opt else "secondary",
                ):
                    st.session_state.huff_trace = opt
                    st.rerun()

with col2:
    huff_codes = {"O": "1", "A": "00", "D": "010", "B": "011"}
    st.markdown(
        '<div class="clean-card"><div class="card-label">완성된 허프만 코드표</div>'
        '<table class="clean-table">'
        '<thead><tr><th>문자</th><th>빈도</th><th>허프만 코드</th><th>소모 비트</th></tr></thead>'
        '<tbody>'
        '<tr><td><b>O</b></td><td>4회</td><td><span class="code-pill">1</span></td><td>4 bits</td></tr>'
        '<tr><td><b>A</b></td><td>3회</td><td><span class="code-pill">00</span></td><td>6 bits</td></tr>'
        '<tr><td><b>D</b></td><td>2회</td><td><span class="code-pill">010</span></td><td>6 bits</td></tr>'
        '<tr><td><b>B</b></td><td>1회</td><td><span class="code-pill">011</span></td><td>3 bits</td></tr>'
        '</tbody></table></div>',
        unsafe_allow_html=True,
    )
    ui.render_bit_strip("AAADDBOOOO", huff_codes)
    st.markdown(
        '<div class="callout callout-green"><b>총 19비트!</b> 사전 압축(30비트)보다 <b>11비트</b> 더 줄어들었습니다.</div>',
        unsafe_allow_html=True,
    )