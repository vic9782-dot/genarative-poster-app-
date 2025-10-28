import streamlit as st
import random
import math
import numpy as np
import matplotlib.pyplot as plt
# (여기에 plt.axis('off') 등 Matplotlib 관련 설정은 넣지 마세요.
#  fig, ax = plt.subplots(...) 아래에 배치되어야 합니다.)

# -------------------------
# 1. 모든 함수 정의는 여기에!
# -------------------------
def random_palette(k=5):
    # return k random pastel-like colors
    return [(random.random(), random.random(), random.random()) for _ in range(k)]

def blob(center=(0.5, 0.5), r=0.3, points=200, wobble=0.15):
    # generate a wobbly closed shape
    angles = np.linspace(0, 2*math.pi, points)
    radii = r * (1 + wobble*(np.random.rand(points)-0.5))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y

# -------------------------
# 2. Streamlit 앱 로직 시작
# -------------------------
st.title("Generative Abstract Poster App")
st.write("슬라이더를 조절하여 실시간으로 포스터를 업데이트하세요!") 

# 사용자가 레이어 수와 wobble 값을 조절할 수 있도록 슬라이더 추가
n_layers = st.slider("Number of Layers", 5, 50, 20)
wobble_min = st.slider("Min Wobble", 0.0, 0.5, 0.01, 0.01)
wobble_max = st.slider("Max Wobble", 0.0, 0.5, 0.1, 0.01)
st.write(f"Wobble Range: [{wobble_min:.2f}, {wobble_max:.2f}]")

random.seed() # 매번 새로운 시드를 사용하여 포스터가 변경되도록 합니다.

# Matplotlib figure와 axes 생성 (이 부분이 line 29 이전에 있어야 함)
fig, ax = plt.subplots(figsize=(7, 10))
ax.axis('off')
ax.set_facecolor((0.98, 0.98, 0.97))

# 여기 line 29에서 함수가 호출됩니다. 이제 함수가 위에 정의되어 있으므로 오류가 해결됩니다.
palette = random_palette(6)

for i in range(n_layers):
    cx, cy = random.random(), random.random()
    rr = random.uniform(0.1, 0.35) 
    wobble_val = random.uniform(wobble_min, wobble_max) 
    
    x, y = blob(center=(cx, cy), r=rr, wobble=wobble_val)
    color = random.choice(palette)
    alpha = random.uniform(0.6, 0.9) 
    
    ax.fill(x, y, color=color, alpha=alpha, edgecolor=(0,0,0,0)) 

ax.text(0.05, 0.95, "Minimal Overlap", fontsize=18, weight='bold', transform=ax.transAxes)
ax.text(0.05, 0.91, "Revised Generative Poster", fontsize=11, transform=ax.transAxes)

ax.set_xlim(0,1); ax.set_ylim(0,1)

# Streamlit에 Matplotlib 그림 표시
st.pyplot(fig)
