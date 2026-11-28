import heapq
from collections import Counter

import streamlit as st
import streamlit.components.v1 as components

CHAR_STYLE = {
    "O": ("#ECFDF5", "#047857", "#10B981"),
    "A": ("#EFF6FF", "#1D4ED8", "#3B82F6"),
    "D": ("#EEF2FF", "#4338CA", "#6366F1"),
    "B": ("#FFF1F2", "#BE123C", "#F43F5E"),
}

LAB_PALETTE = [
    ("#ECFDF5", "#047857", "#10B981"),
    ("#EFF6FF", "#1D4ED8", "#3B82F6"),
    ("#EEF2FF", "#4338CA", "#6366F1"),
    ("#FFF1F2", "#BE123C", "#F43F5E"),
    ("#FEF3C7", "#B45309", "#F59E0B"),
    ("#F3E8FF", "#7E22CE", "#A855F7"),
]


def apply_keynote_style():
    st.markdown(
        """<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');

footer { display: none !important; }

/* 상단 헤더 및 사이드바 열기 버튼 항상 보이게 고정 */
header[data-testid="stHeader"] {
    background: transparent !important;
    z-index: 99999 !important;
}
[data-testid="collapsedControl"],
[data-testid="stExpandSidebarButton"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    z-index: 999999 !important;
    background-color: #FFFFFF !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 8px !important;
    color: #111827 !important;
}

html, body, .stApp {
    font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, 'Malgun Gothic', sans-serif !important;
    background-color: #FAFAFB !important;
    color: #111827 !important;
}
.block-container {
    max-width: 1280px !important;
    padding: 3.2rem 3.5rem 2.5rem 3.5rem !important;
}
.slide-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    padding-bottom: 16px;
    margin-bottom: 24px;
    border-bottom: 1px solid #E5E7EB;
}
.slide-kicker {
    font-size: 0.95rem;
    font-weight: 700;
    color: #2563EB;
    letter-spacing: 0.04em;
    margin-bottom: 6px;
}
.slide-title {
    font-size: 2.1rem !important;
    font-weight: 800 !important;
    color: #0F172A !important;
    letter-spacing: -0.025em;
    margin: 0 !important;
    line-height: 1.2 !important;
}
.clean-card {
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 18px;
    padding: 22px 26px;
    margin-bottom: 16px;
}
.card-label {
    font-size: 0.94rem;
    font-weight: 700;
    color: #6B7280;
    margin-bottom: 10px;
}
.card-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: #111827;
    margin: 0 0 12px 0;
}
.callout {
    padding: 14px 18px;
    border-radius: 12px;
    font-size: 1.02rem;
    line-height: 1.55;
    margin-top: 10px;
}
.callout-neutral { background: #F3F4F6; border: 1px solid #E5E7EB; color: #1F2937; }
.callout-blue { background: #EFF6FF; border: 1px solid #BFDBFE; color: #1E3A8A; }
.callout-green { background: #ECFDF5; border: 1px solid #A7F3D0; color: #065F46; }
.callout-red { background: #FFF1F2; border: 1px solid #FECDD3; color: #9F1239; }
.bit-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    padding: 14px 16px;
    background: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 14px;
    margin: 6px 0 12px 0;
}
.bit-chip {
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-width: 54px;
    padding: 8px 10px;
    border-radius: 10px;
    font-weight: 800;
    font-size: 1.15rem;
    line-height: 1.15;
}
.bit-chip span {
    font-family: 'JetBrains Mono', 'SF Mono', Consolas, monospace;
    font-size: 0.85rem;
    font-weight: 600;
    margin-top: 3px;
    opacity: 0.88;
}
.clean-table { width: 100%; border-collapse: collapse; font-size: 1.05rem; }
.clean-table th {
    text-align: center;
    padding: 11px 8px;
    font-weight: 700;
    color: #6B7280;
    font-size: 0.94rem;
    border-bottom: 2px solid #E5E7EB;
}
.clean-table td {
    text-align: center;
    padding: 12px 8px;
    font-weight: 600;
    color: #1F2937;
    border-bottom: 1px solid #F3F4F6;
}
.clean-table tr:last-child td { border-bottom: none; }
.code-pill {
    display: inline-block;
    font-family: 'JetBrains Mono', 'SF Mono', Consolas, monospace;
    background: #F3F4F6;
    color: #111827;
    padding: 3px 11px;
    border-radius: 8px;
    font-weight: 700;
    font-size: 1.02rem;
}
</style>""",
        unsafe_allow_html=True,
    )


def render_header(kicker: str, title: str):
    # 상단 페이지 이동 메뉴 (사이드바가 접혀도 항상 보임)
    nav_cols = st.columns(5)
    pages = [
        ("streamlit_app.py", "01. 도입"),
        ("pages/1_사전압축.py", "02. 사전 압축"),
        ("pages/2_허프만부호화.py", "03. 허프만 부호화"),
        ("pages/3_압축비비교.py", "04. 압축비 비교"),
        ("pages/4_형성평가.py", "05. 형성평가"),
    ]
    for col, (path, label) in zip(nav_cols, pages):
        with col:
            st.page_link(path, label=label, use_container_width=True)

    st.markdown(
        f'<div class="slide-head" style="margin-top:12px;"><div><div class="slide-kicker">{kicker}</div>'
        f'<h1 class="slide-title">{title}</h1></div></div>',
        unsafe_allow_html=True,
    )


def render_bit_strip(text: str, code_map: dict, style_map: dict = CHAR_STYLE):
    chips = []
    for ch in text:
        bg, fg, bd = style_map.get(ch, ("#F3F4F6", "#111827", "#9CA3AF"))
        chips.append(
            f'<div class="bit-chip" style="background:{bg}; color:{fg}; border:1.5px solid {bd};">'
            f'{ch}<span>{code_map[ch]}</span></div>'
        )
    st.markdown(f'<div class="bit-strip">{"".join(chips)}</div>', unsafe_allow_html=True)


def render_bar_chart(items: list[tuple[str, int, str, str]], height: int | None = None):
    max_val = max(v for _, v, _, _ in items) or 1
    rows = []
    for i, (label, val, color, badge) in enumerate(items):
        pct = max(8, int((val / max_val) * 100))
        mb = "0px" if i == len(items) - 1 else "18px"
        rows.append(
            f'<div style="margin-bottom:{mb};">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
            f'<span style="font-weight:700;color:#111827;font-size:15px;">{label}</span>'
            f'<span style="font-weight:800;color:#0F172A;font-size:15px;">{val} bits '
            f'<span style="margin-left:8px;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;background:#F3F4F6;color:{color};">{badge}</span>'
            f'</span></div>'
            f'<div style="width:100%;background:#F3F4F6;border-radius:10px;height:28px;overflow:hidden;">'
            f'<div style="width:{pct}%;background:{color};height:100%;border-radius:10px;"></div>'
            f'</div></div>'
        )
    calc_height = height or (len(items) * 76 + 54)
    html = (
        '<html><head><style>body{margin:0;padding:2px;background:transparent;'
        'font-family:Pretendard,-apple-system,BlinkMacSystemFont,"Malgun Gothic",sans-serif;}'
        '.box{background:#FFFFFF;border:1px solid #E5E7EB;border-radius:18px;padding:22px 26px;}</style></head>'
        f'<body><div class="box">{"".join(rows)}</div></body></html>'
    )
    components.html(html, height=calc_height)


def build_dynamic_huffman(word: str):
    freq = Counter(word)
    if len(freq) == 1:
        ch = next(iter(freq))
        codes = {ch: "0"}
        bg, fg, bd = LAB_PALETTE[0]
        dot = (
            'digraph { graph [bgcolor="transparent"]; '
            f'N0 [label="{ch} ({freq[ch]})\\n0", shape=box, style="rounded,filled", '
            f'fillcolor="{bg}", color="{bd}", fontcolor="{fg}"]; }}'
        )
        return freq, codes, {ch: LAB_PALETTE[0]}, dot

    heap = []
    uid = 0
    for ch, cnt in sorted(freq.items()):
        heapq.heappush(heap, (cnt, uid, {"id": f"N{uid}", "char": ch, "weight": cnt, "left": None, "right": None}))
        uid += 1

    while len(heap) > 1:
        w1, _, n1 = heapq.heappop(heap)
        w2, _, n2 = heapq.heappop(heap)
        left, right = (n2, n1) if w2 >= w1 else (n1, n2)
        merged = {"id": f"N{uid}", "char": None, "weight": w1 + w2, "left": left, "right": right}
        heapq.heappush(heap, (w1 + w2, uid, merged))
        uid += 1

    root = heap[0][2]
    codes = {}

    def assign(node, prefix=""):
        if node["char"] is not None:
            codes[node["char"]] = prefix or "0"
            return
        assign(node["left"], prefix + "0")
        assign(node["right"], prefix + "1")

    assign(root)
    ordered_chars = sorted(codes.keys(), key=lambda c: (-freq[c], len(codes[c]), c))
    codes = {c: codes[c] for c in ordered_chars}
    style_map = {c: LAB_PALETTE[i % len(LAB_PALETTE)] for i, c in enumerate(ordered_chars)}

    dot_lines = [
        "digraph {",
        'graph [bgcolor="transparent", ordering="out", pad="0.18", nodesep="0.48", ranksep="0.48"];',
        'node [shape=circle, style="filled", fillcolor="#F3F4F6", color="#9CA3AF", fontcolor="#111827", penwidth=1.7, fontname="Pretendard, Malgun Gothic", fontsize=15];',
        'edge [color="#94A3B8", fontcolor="#1E40AF", fontname="Pretendard, Malgun Gothic", fontsize=15, penwidth=1.7, arrowhead=none];',
    ]

    def emit(node, is_root=False):
        if node["char"] is not None:
            ch = node["char"]
            bg, fg, bd = style_map[ch]
            dot_lines.append(
                f'{node["id"]} [label="{ch} ({node["weight"]})\\n{codes[ch]}", '
                f'shape=box, style="rounded,filled", fillcolor="{bg}", color="{bd}", fontcolor="{fg}"];'
            )
            return
        if is_root:
            dot_lines.append(
                f'{node["id"]} [label="{node["weight"]}", fillcolor="#111827", color="#111827", fontcolor="#FFFFFF"];'
            )
        else:
            dot_lines.append(f'{node["id"]} [label="{node["weight"]}"];')
        emit(node["left"])
        emit(node["right"])
        dot_lines.append(f'{node["id"]} -> {node["left"]["id"]} [label=" 0"];')
        dot_lines.append(f'{node["id"]} -> {node["right"]["id"]} [label=" 1"];')

    emit(root, is_root=True)
    dot_lines.append("}")
    return freq, codes, style_map, "\n".join(dot_lines)