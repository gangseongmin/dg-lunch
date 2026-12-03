import streamlit as st
st. title('내 첫👀')
st.write('안녕하세요👌🌹')



import streamlit as st

# --------------------------------
# 1. 페이지 기본 설정
# --------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# --------------------------------
# 2. 앱 제목
# --------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일 (목) 점심 메뉴 🍚")

st.write("오늘의 급식 메뉴에 좋아요를 눌러 주세요!")
st.divider()

# --------------------------------
# 3. 메뉴 이름과 사진 주소
# --------------------------------
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# --------------------------------
# 4. 메뉴별 하트 수 설정
# --------------------------------

# 처음 실행할 때 모든 메뉴의 하트 수를 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = {}

    for menu in menus:
        st.session_state.hearts[menu] = 0

# --------------------------------
# 5. 메뉴 사진과 이름, 하트 버튼 보여 주기
# --------------------------------

for menu, image_url in menus.items():

    # 사진, 메뉴 이름, 하트 버튼 공간 나누기
    col1, col2, col3 = st.columns([1, 3, 1])

    # 메뉴 사진 보여 주기
    with col1:
        st.image(image_url, width=75)

    # 메뉴 이름 보여 주기
    with col2:
        st.write("")
        st.write(f"**{menu}**")

    # 하트 버튼 만들기
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"lunch_heart_{menu}"
        ):
            # 버튼을 누르면 해당 메뉴의 하트 수 1 증가
            st.session_state.hearts[menu] += 1

            # 화면 새로고침
            st.rerun()

# --------------------------------
# 6. 마무리 문구
# --------------------------------
st.divider()

st.success("오늘도 맛있는 점심 먹어요! 💕")

st.caption("두근두근 급식실 | 오늘 가장 인기 있는 메뉴는?")
