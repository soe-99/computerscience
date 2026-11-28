import streamlit as st
import keynote_ui as ui

st.set_page_config(
    page_title="04. 압축비 비교·분석",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

ui.render_header("04 · 압축비 비교·분석", "AAADDBOOOO — 어떤 압축 방식이 가장 효율적일까?")

ui.render_bar_chart(
    [
        ("원본 (8bit 고정)", 80, "#64748B", "기준 100%"),
        ("RLE (런-길이 압축)", 64, "#F59E0B", "압축비 1.25배 (-20.0%)"),
        ("사전 압축 (3bit 고정)", 30, "#4F46E5", "압축비 2.67배 (-62.5%)"),
        ("허프만 부호화 (가변 길이)", 19, "#059669", "압축비 4.21배 (-76.3%)"),
    ]
)

st.markdown(
    '<div class="clean-card"><div class="card-label">핵심 비교 요약</div>'
    '<table class="clean-table">'
    '<thead><tr><th>방식</th><th>비트 길이</th><th>총 크기</th><th>압축비 (원본÷압축)</th><th>특징</th></tr></thead>'
    '<tbody>'
    '<tr><td><b>원본</b></td><td>고정 8bit</td><td>80 bits</td><td>1.00배</td><td>모든 문자 동일 크기</td></tr>'
    '<tr><td><b>RLE</b></td><td>문자+횟수</td><td>64 bits</td><td>1.25배</td><td>연속 반복이 많을 때 유리</td></tr>'
    '<tr><td><b>사전 압축</b></td><td>고정 3bit</td><td>30 bits</td><td>2.67배</td><td>문자 종류가 적을 때 유리</td></tr>'
    '<tr><td><b>허프만</b></td><td>가변 (1~3bit)</td><td><b>19 bits</b></td><td><b>4.21배</b></td><td>빈도 차이가 클수록 최고 효율</td></tr>'
    '</tbody></table></div>',
    unsafe_allow_html=True,
)