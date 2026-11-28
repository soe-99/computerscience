import heapq
from collections import Counter

import streamlit as st
import streamlit.components.v1 as components

CHAR_STYLE = {
    "O": ("#D1FAE5", "#065F46", "#059669"),
    "A": ("#DBEAFE", "#1E40AF", "#2563EB"),
    "D": ("#E0E7FF", "#3730A3", "#4F46E5"),
    "B": ("#FFE4E6", "#9F1239", "#E11D48"),
}

LAB_PALETTE = [
    ("#A7F3D0", "#064E3B", "#059669"),
    ("#BFDBFE", "#1E3A8A", "#2563EB"),
    ("#C7D2FE", "#312E81", "#4F46E5"),
    ("#FECDD3", "#881337", "#E11D48"),
    ("#FDE68A", "#78350F", "#D97706"),
    ("#E9D5FF", "#581C87", "#9333EA"),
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
    st.markdown(
        f'<div class="slide-head"><div><div class="slide-kicker">{kicker}</div>'
        f'<h1 class="slide-title">{title}</h1></div></div>',
        unsafe_allow_html=True,
    )


def render_bit_strip(text: str, code_map: dict, style_map: dict = CHAR_STYLE):
    chips = []
    for ch in text:
        bg, fg, bd = style_map.get(ch, ("#E5E7EB", "#111827", "#6B7280"))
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


def _get_leaves(node):
    if node["char"] is not None:
        return [node]
    return _get_leaves(node["left"]) + _get_leaves(node["right"])


def _get_depth(node):
    if node["char"] is not None:
        return 0
    return 1 + max(_get_depth(node["left"]), _get_depth(node["right"]))


def render_huffman_svg(root, codes: dict, style_map: dict):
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


def build_dynamic_huffman(word: str):
    freq = Counter(word)
    if len(freq) == 1:
        ch = next(iter(freq))
        codes = {ch: "0"}
        root = {"id": "N0", "char": ch, "weight": freq[ch], "left": None, "right": None}
        return freq, codes, {ch: LAB_PALETTE[0]}, root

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
    return freq, codes, style_map, root