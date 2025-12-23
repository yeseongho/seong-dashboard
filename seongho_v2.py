import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# --- 페이지 설정 ---
st.set_page_config(layout="wide", page_title="대구FC 데이터 인사이트 2024")

# --- 스타일링 (이미지 1의 어두운 테마 재현) ---
st.markdown("""
    <style>
    [data-testid="stAppViewContainer"] { background-color: #0b0c10; color: white; }
    .stMetric { background-color: #1f2833; border-radius: 10px; padding: 20px; border-left: 5px solid #00adef; } /* 대구FC 하늘색 */
    h1, h2, h3 { color: #ffffff; }
    </style>
    """, unsafe_allow_html=True)

# --- 제목 ---
st.title("⚽ 대구FC 공식 채널 & 티켓 2024 인사이트")
st.write("데이터를 기반으로 분석한 시즌 성과 지표입니다.")

# --- 상단 메트릭 (통합 회원수 등 큰 지표) ---
top_col1, top_col2 = st.columns([1, 1])
with top_col1:
    st.metric(label="2024 통합 회원수", value="85,420명", delta="전년 대비 3.5배 증가")
with top_col2:
    st.metric(label="전체 예매자 수", value="38,120명", delta="2.8배 증가")

st.markdown("---")

# --- 중간 차트 영역 (3열 구성) ---
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📊 예매 채널 점유율 상승")
    fig1 = go.Figure()
    fig1.add_trace(go.Bar(x=['2022', '2023', '2024'], y=[35, 48, 52], 
                         marker_color='#00adef', text=['35%', '48%', '52%'], textposition='auto'))
    fig1.update_layout(template="plotly_dark", height=300, margin=dict(l=20, r=20, t=20, b=20), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("👩 여성 예매자 비중")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=['2022', '2023', '2024'], y=[25, 38, 36], 
                            mode='lines+markers+text', text=['25%', '38%', '36%'], textposition="top center",
                            line=dict(color='#00adef', width=4), marker=dict(size=10)))
    fig2.update_layout(template="plotly_dark", height=300, paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, use_container_width=True)

with col3:
    st.subheader("📉 현장 구매 감소율")
    fig3 = go.Figure(go.Pie(labels=['온라인', '현장'], values=[92, 8], hole=.6, 
                           marker_colors=['#00adef', '#1f2833']))
    fig3.update_layout(template="plotly_dark", height=300, showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

# --- 하단 마케팅 성과 영역 ---
st.markdown("### 🎯 타겟 마케팅 성과")
m_col1, m_col2 = st.columns(2)
with m_col1:
    st.info("9/1 홈경기 홍보 문자: **45% 유입 성공** (2,100매 예매)")
with m_col2:
    st.success("쿠폰 마케팅: **평균 18% 유도율** (최대 42% 달성)")