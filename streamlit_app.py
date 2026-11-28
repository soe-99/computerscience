import streamlit as st
import keynote_ui as ui

st.set_page_config(
    page_title="01. 도입 · RLE의 한계",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

ui.render_header(
    "01 · 도입",
    "같은 문자가 연속되지 않으면 RLE는 어떻게 될까?",
)

DEFAULT_SAMPLE = "AAADDBOOOO"

PALETTE = [
    ("#DBEAFE", "#1E40AF", "#3B82F6"),  # 파랑
    ("#D1FAE5", "#065F46", "#10B981"),  # 초록
    ("#FEF3C7", "#92400E", "#F59E0B"),  # 앰버
    ("#FFE4E6", "#9F1239", "#F43F5E"),  # 코랄
    ("#E0E7FF", "#3730A3", "#6366F1"),  # 인디고
    ("#F3E8FF", "#6B21A8", "#A855F7"),  # 보라
]

if "rle_sample" not in st.session_state:
    st.session_state.rle_sample = DEFAULT_SAMPLE


def get_char_color(ch: str, color_map: dict):
    if ch not in color_map:
        color_map[ch] = PALETTE[len(color_map) % len(PALETTE)]
    return color_map[ch]


def encode_rle(text: str) -> list[tuple[str, int]]:
    if not text:
        return []
    pairs = []
    cur_ch = text[0]
    cnt = 1
    for ch in text[1:]:
        if ch == cur_ch:
            cnt += 1
        else:
            pairs.append((cur_ch, cnt))
            cur_ch = ch
            cnt = 1
    pairs.append((cur_ch, cnt))
    return pairs


# 상단: 생각해 볼 질문 & 오늘의 학습 목표 (색 유지)
with st.expander("도입 질문 & 오늘의 학습 목표 (클릭하여 펼치기)", expanded=False):
    c_q, c_g = st.columns(2, gap="large")
    with c_q:
        st.markdown(
            '<div class="clean-card" style="margin:0; border-left:4px solid #6366F1;">'
            '<div class="card-label" style="color:#4F46E5;">생각해 볼 질문</div>'
            '<div class="card-title" style="font-size:1.12rem; margin-bottom:6px;">'
            '메신저로 사진을 보낼 때 전송 속도를 줄이려면 어떻게 해야 할까요?</div>'
            '<p style="color:#4B5563; margin:0; line-height:1.6;">'
            '데이터 크기를 줄이는 압축이 필요하며, 연속이 적은 데이터에서는 기존 RLE만으로는 한계가 생깁니다.</p>'
            '</div>',
            unsafe_allow_html=True,
        )
    with c_g:
        st.markdown(
            '<div class="clean-card" style="margin:0; border-left:4px solid #0EA5E9;">'
            '<div class="card-label" style="color:#0284C7;">오늘의 학습 목표</div>'
            '<p style="color:#1F2937; margin:0; line-height:1.7; font-weight:600;">'
            '1. RLE의 한계를 바탕으로 등장 문자 종류에 따른 사전 압축의 원리와 유용성을 설명할 수 있다.<br>'
            '2. 출현 빈도 기반 허프만 부호화로 비트 절감 효율을 비교·분석할 수 있다.</p>'
            '</div>',
            unsafe_allow_html=True,
        )

st.markdown("<div style='height:10px;'></div>", unsafe_allow_html=True)

left, right = st.columns([1.05, 1.25], gap="large")
color_map = {}

with left:
    st.markdown(
        '<div class="clean-card">'
        '<div class="card-label">예시 데이터</div>'
        '<div class="card-title">연속성이 다른 문자열로 RLE 변화를 확인해 보세요</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    p1, p2, p3 = st.columns(3)
    with p1:
        if st.button("AAADDBOOOO", use_container_width=True):
            st.session_state.rle_sample = "AAADDBOOOO"
            st.rerun()
    with p2:
        if st.button("ADBOADBO", use_container_width=True):
            st.session_state.rle_sample = "ADBOADBO"
            st.rerun()
    with p3:
        if st.button("ABCDEFGH", use_container_width=True):
            st.session_state.rle_sample = "ABCDEFGH"
            st.rerun()

    raw_text = st.text_input(
        "문자열 입력",
        value=st.session_state.rle_sample,
        max_chars=24,
        label_visibility="collapsed",
    ).strip().upper()
    st.session_state.rle_sample = raw_text

    if raw_text:
        orig_chips = []
        for ch in raw_text:
            orig_chips.append(
                f'<span style="display:inline-flex; align-items:center; justify-content:center; '
                f'width:38px; height:42px; border-radius:10px; background:#F8FAFC; color:#111827; '
                f'border:1px solid #CBD5E1; font-size:1.2rem; font-weight:800;">{ch}</span>'
            )

        st.markdown(
            f'<div class="clean-card" style="margin-top:12px;">'
            f'<div class="card-label">원본 문자 배열</div>'
            f'<div style="display:flex; flex-wrap:wrap; gap:6px; margin:10px 0 10px 0;">'
            f'{"".join(orig_chips)}</div>'
            f'<div style="color:#6B7280; font-size:0.98rem;">'
            f'총 <b>{len(raw_text)}글자</b> (원본 {len(raw_text) * 8}비트)</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with st.expander("RLE 한계 O/X 확인 (클릭하여 펼치기)", expanded=False):
        ox_choice = st.radio(
            "같은 문자가 연속되지 않아도 RLE는 항상 높은 압축 효율을 낸다.",
            ["O (그렇다)", "X (아니다)"],
            index=None,
            label_visibility="visible",
        )
        if ox_choice == "X (아니다)":
            st.markdown(
                '<div class="callout callout-neutral">'
                '<b>정답!</b> 연속되지 않는 데이터가 늘어나면 묶음이 잘게 쪼개져 RLE 효율이 떨어집니다.'
                '</div>',
                unsafe_allow_html=True,
            )
        elif ox_choice is not None:
            st.markdown(
                '<div class="callout callout-neutral">'
                '다시 생각해 보세요! 연속이 끊길수록 묶음 개수가 늘어나 압축 이점이 줄어듭니다.'
                '</div>',
                unsafe_allow_html=True,
            )

with right:
    if raw_text:
        pairs = encode_rle(raw_text)
        orig_bits = len(raw_text) * 8
        rle_bits = len(pairs) * 16

        # RLE 압축 결과 카드(묶음 칩)는 색 유지
        chips_html = []
        for ch, cnt in pairs:
            bg, fg, bd = get_char_color(ch, color_map)
            chips_html.append(
                f'<div style="display:inline-flex; flex-direction:column; align-items:center; '
                f'justify-content:center; min-width:76px; padding:12px 14px; border-radius:14px; '
                f'background:{bg}; border:2px solid {bd}; color:{fg}; margin:4px;">'
                f'<span style="font-size:1.55rem; font-weight:800; line-height:1.1;">{ch}{cnt}</span>'
                f'<span style="font-size:0.85rem; font-weight:700; opacity:0.88; margin-top:4px;">'
                f'{ch} {cnt}개 연속</span></div>'
            )

        st.markdown(
            f'<div class="clean-card" style="padding:26px 28px;">'
            f'<div style="display:flex; justify-content:space-between; align-items:center;">'
            f'<div class="card-label" style="font-size:1rem; margin:0;">RLE 압축 결과</div>'
            f'<span style="color:#4B5563; font-size:0.92rem; font-weight:700;">묶음 {len(pairs)}개</span></div>'
            f'<div style="display:flex; flex-wrap:wrap; gap:6px; margin:14px 0 18px 0;">'
            f'{"".join(chips_html)}</div>'
            f'<div style="font-size:1.12rem; color:#111827; line-height:1.65; '
            f'padding:14px 16px; background:#F8FAFC; border-radius:12px; border:1px solid #E2E8F0;">'
            f'원본 <b>{orig_bits}비트</b> · 토큰(16비트 기준) 환산 시 <b>{rle_bits}비트</b></div>'
            f'<div class="callout callout-neutral" style="font-size:1.03rem; margin-top:14px;">'
            f'연속되지 않는 데이터에서는 압축 효과가 떨어집니다. '
            f'<b>전송 속도를 더 높이려면 어떤 압축 방법이 필요할까요?</b></div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="clean-card">'
            '<div class="card-label">RLE 압축 결과</div>'
            '<p style="color:#6B7280; margin:0;">왼쪽에 문자열을 입력하면 RLE 결과가 표시됩니다.</p>'
            '</div>',
            unsafe_allow_html=True,
        )