import streamlit as st
import keynote_ui as ui

st.set_page_config(
    page_title="05. 형성평가 & 실습",
    layout="wide",
    initial_sidebar_state="expanded",
)
ui.apply_keynote_style()

if "lab_input" not in st.session_state:
    st.session_state.lab_input = "BANANA"


def set_lab_word(w):
    st.session_state.lab_input = w


ui.render_header("05 · 형성평가 & 단어 실습", "배운 내용을 확인하고 직접 허프만 트리를 만들어 보자")

word = st.session_state.lab_input.strip().upper()
left, right = st.columns([1, 1.25], gap="large")

with left:
    st.markdown(
        '<div class="clean-card"><div class="card-label">형성평가 Q1</div>'
        '<div class="card-title">허프만 부호화는 출현 빈도가 높은 문자에 ( &nbsp;&nbsp;&nbsp; ) 비트를 할당한다.</div></div>',
        unsafe_allow_html=True,
    )
    q1_choice = st.radio(
        "Q1 선택",
        ["짧은", "긴"],
        horizontal=True,
        index=None,
        label_visibility="collapsed",
    )
    if q1_choice == "짧은":
        st.markdown('<div class="callout callout-green"><b>정답!</b> 자주 나올수록 짧은 비트를 써야 전체 크기가 줄어듭니다.</div>', unsafe_allow_html=True)
    elif q1_choice is not None:
        st.markdown('<div class="callout callout-red">다시 생각해 보세요! 자주 나오는 문자가 길면 전체 비트가 커집니다.</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    if word:
        freq_q, codes_q, _, _ = ui.build_dynamic_huffman(word)
        unique_chars = list(dict.fromkeys(word))
        min_len = min(len(c) for c in codes_q.values())
        shortest_chars = [ch for ch, code in codes_q.items() if len(code) == min_len]

        st.markdown(
            f'<div class="clean-card"><div class="card-label">형성평가 Q2 (오른쪽 단어와 연동)</div>'
            f'<div class="card-title"><code>{word}</code> 압축 시 가장 짧은 비트를 받는 문자는?</div></div>',
            unsafe_allow_html=True,
        )
        q2_choice = st.radio(
            "Q2 선택",
            unique_chars,
            horizontal=True,
            index=None,
            label_visibility="collapsed",
        )
        if q2_choice in shortest_chars:
            st.markdown(
                f'<div class="callout callout-green"><b>정답!</b> <b>{", ".join(shortest_chars)}</b>의 출현 빈도가 가장 높아 가장 짧은 비트({min_len}bit)를 받습니다. 오른쪽 트리에서 확인해 보세요!</div>',
                unsafe_allow_html=True,
            )
        elif q2_choice is not None:
            st.markdown(
                f'<div class="callout callout-red">아쉬워요! 오른쪽 트리에서 가장 짧은 코드({min_len}bit)를 가진 문자를 확인해 보세요.</div>',
                unsafe_allow_html=True,
            )

with right:
    st.markdown('<div class="card-label">실시간 허프만 트리 생성기 (복습용)</div>', unsafe_allow_html=True)
    p1, p2, p3, p4 = st.columns(4)
    for col, w in zip([p1, p2, p3, p4], ["BANANA", "APPLE", "MISSISSIPPI", "AAADDBOOOO"]):
        with col:
            st.button(w, key=f"pre_{w}", width="stretch", on_click=set_lab_word, args=(w,))

    word_input = st.text_input("영문 단어 입력 (수정 시 왼쪽 Q2도 함께 변경)", key="lab_input").strip().upper()
    if word_input:
        freq, codes, style_map, dot = ui.build_dynamic_huffman(word_input)
        st.graphviz_chart(dot, width="stretch")
        ui.render_bit_strip(word_input, codes, style_map)
        orig = len(word_input) * 8
        huff = sum(len(codes[c]) for c in word_input)
        st.markdown(
            f'<div class="callout callout-blue"><b>{word_input}</b>: 원본 {orig}비트 → 허프만 <b>{huff}비트</b> '
            f'(압축비 <b>{orig/huff:.2f}배</b>)</div>',
            unsafe_allow_html=True,
        )

st.markdown("<div style='height:18px;'></div>", unsafe_allow_html=True)
s1, s2 = st.columns(2, gap="large")
with s1:
    st.markdown(
        '<div class="clean-card"><div class="card-label">개념 구조화 요약</div>'
        '<p style="color:#374151;margin:0;line-height:1.7;">'
        '• <b>사전 압축:</b> 등장 문자 종류 기반 <b>고정 비트</b> 할당<br>'
        '• <b>허프만 부호화:</b> 5단계 빈도 트리 기반 <b>가변 비트</b> 할당</p></div>',
        unsafe_allow_html=True,
    )
with s2:
    st.markdown(
        '<div class="clean-card"><div class="card-label">다음 차시 예고</div>'
        '<p style="color:#374151;margin:0;line-height:1.7;">'
        '오늘 배운 허프만 5단계 로직을 <b>파이썬 코드로 직접 구현</b>해 보는 데이터 압축 실습을 진행합니다.</p></div>',
        unsafe_allow_html=True,
    )