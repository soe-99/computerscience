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


ui.render_header("05 · 형성평가 & 차시 정리", "배운 내용을 확인하고 오늘 수업을 정리해 봅시다")

word = st.session_state.lab_input.strip().upper()
left, right = st.columns([1.15, 1], gap="large")

with left:
    st.markdown(
        '<div class="clean-card"><div class="card-label">형성평가 1</div>'
        '<div class="card-title">허프만 부호화는 출현 빈도가 높은 문자에 ( &nbsp;&nbsp;&nbsp; ) 비트를 할당한다.</div></div>',
        unsafe_allow_html=True,
    )
    q1_choice = st.radio(
        "형성평가 1 선택",
        ["짧은", "긴"],
        horizontal=True,
        index=None,
        label_visibility="collapsed",
    )
    if q1_choice == "짧은":
        st.markdown(
            '<div class="callout callout-green"><b>정답!</b> 출현 빈도가 높을수록 짧은 비트를 할당해야 전체 비트 수를 줄일 수 있습니다.</div>',
            unsafe_allow_html=True,
        )
    elif q1_choice is not None:
        st.markdown(
            '<div class="callout callout-red">다시 생각해 보세요! 자주 등장하는 문자에 긴 비트를 주면 전체 크기가 커집니다.</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    target_word = word if word else "BANANA"
    _, codes_q, _, _ = ui.build_dynamic_huffman(target_word)
    unique_chars = list(dict.fromkeys(target_word))
    min_len = min(len(c) for c in codes_q.values())
    shortest_chars = [ch for ch, code in codes_q.items() if len(code) == min_len]

    st.markdown(
        f'<div class="clean-card"><div class="card-label">형성평가 2</div>'
        f'<div class="card-title"><code>{target_word}</code> 압축 시 가장 짧은 비트를 받는 문자는?</div></div>',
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
        st.markdown(
            f'<div class="callout callout-green"><b>정답!</b> (정답: <b>{", ".join(shortest_chars)}</b>) '
            f'출현 빈도가 높아 가장 짧은 {min_len}비트 코드를 받습니다.</div>',
            unsafe_allow_html=True,
        )
    elif q2_choice is not None:
        st.markdown(
            f'<div class="callout callout-red">아쉬워요! 오른쪽 허프만 트리에서 각 문자의 비트 길이를 확인해 보세요.</div>',
            unsafe_allow_html=True,
        )

with right:
    with st.expander("허프만 코딩 트리 생성기 (접기 / 펼치기)", expanded=False):
        p1, p2, p3, p4 = st.columns(4)
        for col, w in zip([p1, p2, p3, p4], ["BANANA", "APPLE", "MISSISSIPPI", "AAADDBOOOO"]):
            with col:
                st.button(w, key=f"pre_{w}", width="stretch", on_click=set_lab_word, args=(w,))

        word_input = st.text_input("다른 단어 입력 (예시 변경 가능)", key="lab_input").strip().upper()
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
        '<div class="clean-card"><div class="card-label">[개념 구조화 요약]</div>'
        '<p style="color:#374151;margin:0;line-height:1.75;">'
        '• <b>사전 압축:</b> 중복 데이터 기반 고정 비트<br>'
        '• <b>허프만 부호화:</b> 5단계 빈도 트리 기반 가변 비트</p></div>',
        unsafe_allow_html=True,
    )
with s2:
    st.markdown(
        '<div class="clean-card"><div class="card-label">[차시 예고]</div>'
        '<p style="color:#374151;margin:0;line-height:1.75;">'
        '<b>다음 시간:</b> 오늘 배운 5단계 로직을 파이썬 코드로 직접 짜보는 데이터 압축 실습</p></div>',
        unsafe_allow_html=True,
    )