import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# 1. 데이터셋 구축 (팀원들이 조사한 데이터)
data = [
    {"이름": "칠곡군청 AED", "종류": "의료", "위도": 35.9955752, "경도": 128.4016789, "점수": 4, "특징": "1층 로비 06:00~24:00"},
    {"이름": "왜관역 AED", "종류": "의료", "위도": 35.99182, "경도": 128.40039, "점수": 4, "특징": "역 맞이방 이용시간 미확인"},
    {"이름": "칠곡군보건소", "종류": "의료", "위도": 35.990708, "경도": 128.4186406, "점수": 3, "특징": "관문로1길 30 평일 09:00~18:00"},
    {"이름": "하나약국", "종류": "의료", "위도": 35.9963564, "경도": 128.3992113, "점수": 2, "특징": "중앙로 240 운영시간 미확인"},
    {"이름": "요한약국", "종류": "의료", "위도": 35.9897902, "경도": 128.3996871, "점수": 2, "특징": "중앙로 166 운영시간 미확인"},
    {"이름": "칠곡군립도서관", "종류": "정서", "위도": 35.9752932, "경도": 128.3990, "점수": 5, "특징": "조용 풍경 좋음 산책로 있음"},
    {"이름": "태왕 아너스", "종류": "정서", "위도": 35.9787364, "경도": 128.4028134, "점수": 4, "특징": "공원 산책로 있음 경치 좋음"},
    {"이름": "휴포레 아파트", "종류": "정서", "위도": 35.9844457, "경도": 128.3947124, "점수": 3, "특징": "공원 산책로 있음 경치 보통"},
    {"이름": "순심여자고등학교", "종류": "정서", "위도": 35.9867105, "경도": 128.3963411, "점수": 5, "특징": "교정 예쁨 산책 가능"},
    {"이름": "낙동강변", "종류": "정서", "위도": 35.9935, "경도": 128.3925, "점수": 5, "특징": "풍경 좋음 산책 가능"},
    {"이름": "칠곡보", "종류": "정서", "위도": 36.0010, "경도": 128.3840, "점수": 5, "특징": "산책 가능 낙동강뷰"},
    {"이름": "소공원", "종류": "정서", "위도": 35.998362, "경도": 128.3975, "점수": 3, "특징": "치안 주의 놀이터 있음"},
    {"이름": "왜관역(정서)", "종류": "정서", "위도": 35.99205, "경도": 128.40048, "점수": 3, "특징": "기차 소리 북적임"},
    {"이름": "왜관역", "종류": "이동", "위도": 35.99182, "경도": 128.40039, "점수": 3, "특징": "주요 교통 거점"},
    {"이름": "왜관북부정류장", "종류": "이동", "위도": 35.99727, "경도": 128.3985, "점수": 3, "특징": "대구 방면 버스 노선"},
    {"이름": "왜관남부정류장", "종류": "이동", "위도": 35.98907, "경도": 128.39959, "점수": 3, "특징": "구미 방면 버스 노선"}
]
df = pd.DataFrame(data)

# 2. 페이지 설정
st.set_page_config(page_title="Life-Line Dashboard", layout="wide")

st.title("🛡️ Life-Line: 생명돌봄 맞춤형 경로 안내")
st.write("목적지를 선택하면 최적의 경로를 시각화합니다.")

# 3. 사이드바: 모드 및 경로 선택
st.sidebar.header("📍 경로 설정")
mode = st.sidebar.radio("탐색 모드", ["의료/안전 모드", "정서/회복 모드"])

# 출발지와 목적지 선택 (모드에 맞는 데이터만 필터링)
if mode == "의료/안전 모드":
    target_df = df[df['종류'].isin(['의료', '이동'])]
    line_color = 'red'
else:
    target_df = df[df['종류'].isin(['정서', '이동'])]
    line_color = 'green'

start_point = st.sidebar.selectbox("출발지 선택", target_df['이름'].tolist())
end_point = st.sidebar.selectbox("목적지 선택", target_df['이름'].tolist())

# 4. 지도 구현
m = folium.Map(location=[35.992, 128.400], zoom_start=13, tiles='OpenStreetMap')

# 선택된 지점의 좌표 가져오기
start_row = df[df['이름'] == start_point].iloc[0]
end_row = df[df['이름'] == end_point].iloc[0]

# 1. 모든 관련 지점 마커 찍기
for idx, row in target_df.iterrows():
    folium.Marker(
        location=[row['위도'], row['경도']],
        popup=f"{row['이름']} ({row['점수']}점)",
        tooltip=row['이름'],
        icon=folium.Icon(color=line_color, icon='info-circle')
    ).add_to(m)

# 2. 출발지-목적지 연결 선(Line) 그리기
if start_point != end_point:
    folium.PolyLine(
        locations=[[start_row['위도'], start_row['경도']], [end_row['위도'], end_row['경도']]],
        color=line_color,
        weight=5,
        opacity=0.8
    ).add_to(m)
    
    # 출발지와 목적지에 특별한 표시
    folium.Marker([start_row['위도'], start_row['경도']], icon=folium.Icon(color='blue', icon='play')).add_to(m)
    folium.Marker([end_row['위도'], end_row['경도']], icon=folium.Icon(color='black', icon='stop')).add_to(m)

# 5. 지도 출력 및 정보 표시
st_folium(m, width=1000, height=500)

st.write(f"**현재 경로:** {start_point} $\rightarrow$ {end_point}")
st.write("---")
st.write("### 📊 선택된 데이터 정보")
st.dataframe(df[df['이름'].isin([start_point, end_point])])
