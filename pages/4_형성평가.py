import streamlit as st
import streamlit.components.v1 as components
import keynote_ui as ui

st.set_page_config(
    page_title="05. 형성평가 & 정리",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

st.markdown(
    """<style>
.clean-card {
    padding: 20px 24px !important;
    margin-bottom: 10px !important;
}
.card-title {
    font-size: 1.15rem !important;
    line-height: 1.55 !important;
    margin: 0 !important;
}
.callout {
    padding: 14px 18px !important;
    line-height: 1.65 !important;
    margin-top: 8px !important;
    margin-bottom: 6px !important;
}
.mini-tag {
    display: inline-block;
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 800;
}
div[data-testid="stRadio"] {
    margin-top: 2px !important;
    margin-bottom: 6px !important;
}
div[data-testid="stRadio"] label {
    font-size: 1rem !important;
    line-height: 1.5 !important;
}
</style>""",
    unsafe_allow_html=True,
)

QUIZ_WORD = "BANANA"

if "lab_input" not in st.session_state:
    st.session_state.lab_input = QUIZ_WORD


def set_lab_word(w: str):
    st.session_state.lab_input = w


def _get_leaves(node):
    if node["char"] is not None:
        return [node]
    return _get_leaves(node["left"]) + _get_leaves(node["right"])


def _get_depth(node):
    if node["char"] is not None:
        return 0
    return 1 + max(_get_depth(node["left"]), _get_depth(node["right"]))


def draw_huffman_tree(root, codes: dict, style_map: dict):
    leaves = _get_leaves(root)
    depth = max(1, _get_depth(root))
    col_gap = 86
    row_gap = 84
    pad_x = 46
    pad_y = 38

    width = max(340, len(leaves) * col_gap + pad_x * 2)
    height = depth * row_gap + pad_y * 2 + 24

    positions = {}
    leaf_x = {}
    for idx, leaf in enumerate(leaves):
        leaf_x[leaf["id"]] = pad_x + idx * col_gap + col_gap // 2

    def place(node, d=0):
        y = pad_y + d * row_gap
        if node["char"] is not None:
            x = leaf_x[node["id"]]
        else:
            x1 = place(node["left"], d + 1)
            x2 = place(node["right"], d + 1)
            x = (x1 + x2) / 2
        positions[node["id"]] = (x, y)
        return x

    place(root, 0)

    edges_svg = []
    nodes_svg = []

    def walk(node, is_root=False):
        x, y = positions[node["id"]]
        if node["char"] is not None:
            ch = node["char"]
            bg, fg, bd = style_map[ch]
            bw, bh = 64, 42
            nodes_svg.append(
                f'<rect x="{x - bw/2:.1f}" y="{y - bh/2:.1f}" width="{bw}" height="{bh}" rx="10" '
                f'fill="{bg}" stroke="{bd}" stroke-width="2"/>'
                f'<text x="{x:.1f}" y="{y - 3:.1f}" text-anchor="middle" fill="{fg}" '
                f'font-size="13" font-weight="800">{ch} ({node["weight"]})</text>'
                f'<text x="{x:.1f}" y="{y + 14:.1f}" text-anchor="middle" fill="{fg}" '
                f'font-size="11.5" font-weight="700">{codes[ch]}</text>'
            )
            return

        for child, bit in [(node["left"], "0"), (node["right"], "1")]:
            cx, cy = positions[child["id"]]
            mx, my = (x + cx) / 2, (y + cy) / 2
            edges_svg.append(
                f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" '
                f'stroke="#64748B" stroke-width="2"/>'
                f'<rect x="{mx - 10:.1f}" y="{my - 11:.1f}" width="20" height="18" rx="5" fill="#EFF6FF"/>'
                f'<text x="{mx:.1f}" y="{my + 2:.1f}" text-anchor="middle" fill="#1D4ED8" '
                f'font-size="12" font-weight="800">{bit}</text>'
            )
            walk(child, is_root=False)

        r = 18
        fill = "#111827" if is_root else "#E5E7EB"
        stroke = "#111827" if is_root else "#6B7280"
        text_fill = "#FFFFFF" if is_root else "#111827"
        nodes_svg.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" fill="{text_fill}" '
            f'font-size="13" font-weight="800">{node["weight"]}</text>'
        )

    walk(root, is_root=True)

    html = (
        '<html><head><style>body{margin:0;padding:4px;background:transparent;'
        'font-family:Pretendard,-apple-system,BlinkMacSystemFont,"Malgun Gothic",sans-serif;}'
        '.card{background:#FFFFFF;border:1px solid #E5E7EB;border-radius:16px;padding:10px;overflow-x:auto;}</style></head>'
        f'<body><div class="card"><svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'xmlns="http://www.w3.org/2000/svg">{"".join(edges_svg)}{"".join(nodes_svg)}</svg></div></body></html>'
    )
    components.html(html, height=min(height + 24, 420), scrolling=True)


ui.render_header("05 · 형성평가 & 차시 정리", "사전 압축과 허프만 부호화의 핵심을 점검해 봅시다")

left, right = st.columns([1.15, 1], gap="large")

_, codes_q, _, _ = ui.build_dynamic_huffman(QUIZ_WORD)
orig_b = len(QUIZ_WORD) * 8
dict_fixed_b = len(QUIZ_WORD) * 2
huff_b = sum(len(codes_q[c]) for c in QUIZ_WORD)
saved_vs_orig_pct = (1 - huff_b / orig_b) * 100

with left:
    st.markdown(
        '<div class="clean-card" style="border-left:4px solid #6366F1;">'
        '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">'
        '<span class="card-label" style="color:#4F46E5; margin:0;">형성평가 1 · 사전 압축</span>'
        '<span class="mini-tag" style="background:#E0E7FF; color:#3730A3;">고정 비트</span>'
        '</div>'
        '<div class="card-title">연속성이 약한 데이터에서 사전 압축이 유용한 이유는?</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    q1_choice = st.radio(
        "형성평가 1 선택",
        [
            "등장 문자 수만큼 짧은 고정 비트 사용",
            "문자별 빈도 트리로 가변 비트 생성",
        ],
        index=None,
        label_visibility="collapsed",
    )
    if q1_choice == "등장 문자 수만큼 짧은 고정 비트 사용":
        st.markdown(
            '<div class="callout callout-green">'
            '<b>정답!</b> 등장 문자 종류에 맞춰 짧은 고정 비트를 쓰므로 연속이 없어도 압축됩니다.'
            '</div>',
            unsafe_allow_html=True,
        )
    elif q1_choice is not None:
        st.markdown(
            '<div class="callout callout-red">'
            '빈도 트리로 길이를 다르게 주는 건 <b>허프만 부호화</b>예요.'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

    unique_chars = list(dict.fromkeys(QUIZ_WORD))
    min_len = min(len(c) for c in codes_q.values())
    shortest_chars = [ch for ch, code in codes_q.items() if len(code) == min_len]

    st.markdown(
        '<div class="clean-card" style="border-left:4px solid #10B981;">'
        '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">'
        '<span class="card-label" style="color:#059669; margin:0;">형성평가 2 · 허프만 부호화 (BANANA)</span>'
        '<span class="mini-tag" style="background:#D1FAE5; color:#065F46;">빈도 기반</span>'
        '</div>'
        '<div class="card-title"><b>BANANA</b> (<b>A</b> 3회, <b>N</b> 2회, <b>B</b> 1회) 압축 시 '
        '가장 짧은 비트 코드를 받는 문자는?</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    q2_choice = st.radio(
        "형성평가 2 선택",
        unique_chars,
        horizontal=True,
        index=None,
        label_visibility="collapsed",
    )
    if q2_choice in shortest_chars:
        ans_str = ", ".join(shortest_chars)
        st.markdown(
            f'<div class="callout callout-green">'
            f'<b>정답! (정답: {ans_str})</b> — 가장 짧은 <b>{min_len}비트</b> 코드(<b>{codes_q[q2_choice]}</b>) 할당<br>'
            f'• 원본(8비트): <b>{orig_b}비트</b> &nbsp;|&nbsp; '
            f'사전 압축 가정(<b>B, A, N</b> 2비트): <b>{dict_fixed_b}비트</b> &nbsp;|&nbsp; '
            f'허프만: <b>{huff_b}비트</b> (원본 대비 <b>{saved_vs_orig_pct:.1f}% 절감</b>)'
            f'</div>',
            unsafe_allow_html=True,
        )
    elif q2_choice is not None:
        st.markdown(
            '<div class="callout callout-red">'
            '<b>BANANA</b>에서 가장 많이 등장하는 문자를 확인해 보세요.'
            '</div>',
            unsafe_allow_html=True,
        )

with right:
    with st.expander("허프만 트리 & 단어 바꿔보기 (접기 / 펼치기)", expanded=False):
        presets = ["BANANA", "MISSISSIPPI", "AAADDBOOOO", "ABRACADABRA"]
        cols = st.columns(len(presets))
        for col, w in zip(cols, presets):
            with col:
                st.button(w, key=f"pre_{w}", use_container_width=True, on_click=set_lab_word, args=(w,))

        st.markdown("<div style='height:6px;'></div>", unsafe_allow_html=True)
        word_input = st.text_input("다른 단어 입력", key="lab_input").strip().upper()
        if word_input:
            _, codes, style_map, root = ui.build_dynamic_huffman(word_input)
            draw_huffman_tree(root, codes, style_map)
            ui.render_bit_strip(word_input, codes, style_map)
            orig = len(word_input) * 8
            huff = sum(len(codes[c]) for c in word_input)
            st.markdown(
                f'<div class="callout callout-blue"><b>{word_input}</b>: 원본 {orig}비트 → 허프만 <b>{huff}비트</b> '
                f'(압축비 <b>{orig/huff:.2f}배</b>)</div>',
                unsafe_allow_html=True,
            )

st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
s1, s2 = st.columns(2, gap="large")
with s1:
    st.markdown(
        '<div class="clean-card" style="border-top:3px solid #3B82F6;">'
        '<div class="card-label" style="color:#2563EB;">[개념 구조화 요약]</div>'
        '<p style="color:#374151;margin:0;line-height:1.8;">'
        '• <b>사전 압축:</b> 등장 문자 종류 기반 고정 비트<br>'
        '• <b>허프만 부호화:</b> 출현 빈도 트리 기반 가변 비트</p></div>',
        unsafe_allow_html=True,
    )
with s2:
    st.markdown(
        '<div class="clean-card" style="border-top:3px solid #F59E0B;">'
        '<div class="card-label" style="color:#B45309;">[차시 예고]</div>'
        '<p style="color:#374151;margin:0;line-height:1.8;">'
        '<b>다음 시간:</b> 오늘 배운 압축 원리를 파이썬 코드로 구현하는 실습</p></div>',
        unsafe_allow_html=True,
    )