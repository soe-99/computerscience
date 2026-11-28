import streamlit as st
import keynote_ui as ui

st.set_page_config(
    page_title="02. 사전 압축",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

ui.render_header("02 · 사전 압축", "등장하는 문자만 모아 짧은 고정 비트로 바꾸기")

dict_codes = {"A": "001", "D": "010", "B": "011", "O": "100"}
c1, c2 = st.columns([1.2, 1], gap="large")

with c1:
    st.markdown(
        '<div class="clean-card"><div class="card-label">핵심 원리</div>'
        '<div class="card-title">8비트 대신 3비트 고정 코드표(사전) 사용</div>'
        '<p style="color:#4B5563;margin:0;"><code>AAADDBOOOO</code>에는 문자가 4종류뿐이므로, 8비트 대신 <b>3비트</b>만 써도 충분히 구분할 수 있습니다.</p></div>',
        unsafe_allow_html=True,
    )
    ui.render_bit_strip("AAADDBOOOO", dict_codes)
    st.markdown(
        '<div class="callout callout-blue"><b>압축 크기:</b> 10글자 × 3비트 = <b>30비트</b> &nbsp;|&nbsp; '
        '<b>압축비:</b> 80/30 = <b>2.67배</b> (62.5% 절감)</div>',
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        '<div class="clean-card"><div class="card-label">사전(코드표)</div>'
        '<table class="clean-table">'
        '<thead><tr><th>문자</th><th>출현 빈도</th><th>사전 코드 (3bit)</th></tr></thead>'
        '<tbody>'
        '<tr><td><b>O</b></td><td>4회</td><td><span class="code-pill">100</span></td></tr>'
        '<tr><td><b>A</b></td><td>3회</td><td><span class="code-pill">001</span></td></tr>'
        '<tr><td><b>D</b></td><td>2회</td><td><span class="code-pill">010</span></td></tr>'
        '<tr><td><b>B</b></td><td>1회</td><td><span class="code-pill">011</span></td></tr>'
        '</tbody></table></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="callout callout-neutral"><b>한계점:</b> 4번 나오는 <b>O</b>와 1번 나오는 <b>B</b>가 똑같이 3비트를 차지합니다. '
        '자주 나오는 문자에 더 짧은 비트를 주면 어떨까요?</div>',
        unsafe_allow_html=True,
    )