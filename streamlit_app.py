import streamlit as st
import keynote_ui as ui

st.set_page_config(
    page_title="01. 도입 · RLE의 한계",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

if "show_rle" not in st.session_state:
    st.session_state.show_rle = False
if "ox_ans" not in st.session_state:
    st.session_state.ox_ans = None

ui.render_header("01 · 도입", "같은 문자가 연속되지 않으면 RLE는 어떻게 될까?")

c1, c2 = st.columns([1.15, 1], gap="large")
with c1:
    st.markdown(
        '<div class="clean-card"><div class="card-label">오늘의 예시 문자열 (10글자)</div>'
        '<div class="card-title">AAADDBOOOO</div>'
        '<p style="color:#4B5563;margin:0;">기본 8비트(ASCII)로 저장하면 <b>10글자 × 8비트 = 80비트</b>가 필요합니다.</p></div>',
        unsafe_allow_html=True,
    )
    ui.render_bit_strip("AAADDBOOOO", {c: "8bit" for c in "ADBO"})

    if st.button("RLE(런-길이 압축) 결과 확인하기", type="primary"):
        st.session_state.show_rle = not st.session_state.show_rle

    if st.session_state.show_rle:
        st.markdown(
            '<div class="callout callout-blue">'
            '<b>RLE 압축 결과:</b> <code>A3 D2 B1 O4</code> (8글자 × 8비트 = <b>64비트</b>)<br>'
            '연속되지 않는 데이터에서는 압축 효과가 크게 떨어집니다. '
            '<b>데이터 크기를 더 줄여 전송 시간을 단축하려면</b> 어떤 방법이 필요할까요?'
            '</div>',
            unsafe_allow_html=True,
        )

with c2:
    st.markdown(
        '<div class="clean-card"><div class="card-label">생각 열기 · OX 퀴즈</div>'
        '<div class="card-title">RLE 압축은 모든 문자열에서 항상 크기를 줄여준다?</div></div>',
        unsafe_allow_html=True,
    )
    b1, b2 = st.columns(2)
    with b1:
        if st.button("⭕ 맞다 (O)", width="stretch"):
            st.session_state.ox_ans = "O"
    with b2:
        if st.button("❌ 아니다 (X)", width="stretch"):
            st.session_state.ox_ans = "X"

    if st.session_state.ox_ans == "X":
        st.markdown(
            '<div class="callout callout-green"><b>정답입니다!</b> RLE는 연속 반복이 적은 데이터에 한계가 있습니다. '
            '전송 시간을 더 줄이기 위해 <b>사전 압축</b>과 <b>허프만 부호화</b>를 배워 봅시다.</div>',
            unsafe_allow_html=True,
        )
    elif st.session_state.ox_ans == "O":
        st.markdown(
            '<div class="callout callout-red"><b>아쉬워요!</b> 연속되지 않는 데이터가 많으면 RLE는 오히려 크기가 커질 수 있습니다.</div>',
            unsafe_allow_html=True,
        )