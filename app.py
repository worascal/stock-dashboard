import streamlit as st
import yfinance as yf
import datetime
import pandas as pd

# 페이지 설정 (넓게 보기)
st.set_page_config(layout="wide")

st.title("🤖 AI 빅테크 7대장 주가 대시보드")
st.markdown("대표적인 AI 관련주(매그니피센트 7)의 일자별 종가를 비교합니다.")

# --- 사이드바 설정 ---
st.sidebar.header('📊 분석 옵션')

# 1. 분석할 종목 리스트 정의
tech_tickers = {
    '엔비디아 (NVDA)': 'NVDA',
    '마이크로소프트 (MSFT)': 'MSFT',
    '구글 (GOOGL)': 'GOOGL',
    '아마존 (AMZN)': 'AMZN',
    '메타 (META)': 'META',
    '애플 (AAPL)': 'AAPL',
    '테슬라 (TSLA)': 'TSLA'
}

# 2. 멀티 선택 박스
selected_names = st.sidebar.multiselect(
    "종목을 선택하세요 (다중 선택 가능)",
    options=list(tech_tickers.keys()),
    default=['엔비디아 (NVDA)', '마이크로소프트 (MSFT)', '구글 (GOOGL)']
)

selected_symbols = [tech_tickers[name] for name in selected_names]

# 3. 날짜 선택
start_date = st.sidebar.date_input("시작 날짜", datetime.date(2024, 1, 1))
end_date = datetime.date.today()

# --- 메인 화면 로직 ---
if len(selected_symbols) > 0:
    with st.spinner('데이터를 불러오는 중입니다... ⏳'):
        df = yf.download(selected_symbols, start=start_date, end=end_date)['Close']

    st.subheader("📈 주가 변동 추이")
    st.line_chart(df)

    st.subheader("📋 일자별 상세 가격 ($)")
    st.dataframe(df.sort_index(ascending=False), use_container_width=True)

else:
    st.info("👈 왼쪽 사이드바에서 분석할 종목을 선택해주세요!")
