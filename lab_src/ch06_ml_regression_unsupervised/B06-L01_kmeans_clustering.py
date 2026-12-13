# %% [markdown]
# # B06-L01 · K-평균 군집화와 엘보우 메소드
#
# **목표**: 스케일링한 Mall Customers 데이터를 `KMeans` 로 군집화하고, 엘보우(inertia)와 실루엣 점수로 K 를 고른다.
#
# **소요시간**: 20분

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from labenv import data_path

# %% [markdown]
# ## Step 1. 데이터 준비 (Practice 6-1)
#
# `Annual Income (k$)`, `Spending Score (1-100)` 두 컬럼만 추출한다.

# %%
customers = pd.read_csv(data_path("ml2_Mall_Customers.csv"))
print(customers.shape)
customers.head()

# %%
# TODO-START: customers 에서 두 컬럼('Annual Income (k$)', 'Spending Score (1-100)')만 골라 DataFrame df 로 만들기
cols = ["Annual Income (k$)", "Spending Score (1-100)"]
df = customers[cols]
# TODO-END
assert df.shape == (200, 2)

# %% [markdown]
# ## Step 2. 스케일링
#
# K-평균은 **거리**를 쓰므로 스케일을 맞춘다. 결과(ndarray)를 새 변수 `X` 에 담아 원본 DataFrame 의 컬럼 이름을 보존한다.

# %%
# TODO-START: MinMaxScaler 로 df 를 fit_transform 하여 X 에 저장
sc = MinMaxScaler()
X = sc.fit_transform(df)
# TODO-END
print(X[:3])
assert X.min() == 0 and X.max() == 1

# %% [markdown]
# ## Step 3. K=3 학습과 예측
#
# `n_init` 을 명시하고 `random_state` 를 고정해 재현 가능하게 한다. 군집 번호(label)는 실행마다 바뀔 수 있는 임의의 이름표다.

# %%
# TODO-START: KMeans(n_clusters=3, n_init=10, random_state=42) 를 X 에 fit 하고 labels 에 model.predict(X) 저장
model = KMeans(n_clusters=3, n_init=10, random_state=42)
model.fit(X)
labels = model.predict(X)
# TODO-END
plot_df = df.copy()
plot_df["label"] = labels
print(labels[:30])
assert len(labels) == 200 and len(set(labels)) == 3

# %%
sns.scatterplot(data=plot_df, x="Annual Income (k$)", y="Spending Score (1-100)", hue="label", palette="tab10")
plt.show()

# %% [markdown]
# ## Step 4. 엘보우 메소드와 실루엣 점수
#
# K 를 1~9 로 바꾸며 `inertia_`(군집 내 제곱합, SSE)를 기록한다. inertia 는 K 가 커질수록 항상 감소하므로 감소폭이 꺾이는 지점을 찾는다.
# `silhouette_score` 는 **-1~1**, 클수록 군집이 잘 분리되었다는 뜻이며 K≥2 에서만 계산된다.

# %%
inertia, sil = [], {}
# TODO-START: k=1..9 에 대해 KMeans(n_clusters=k, n_init=10, random_state=42) 학습, inertia 에 model.inertia_ 추가, k>=2 이면 sil[k] 에 silhouette_score(X, 라벨) 저장
for k in range(1, 10):
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    inertia.append(km.inertia_)
    if k >= 2:
        sil[k] = silhouette_score(X, km.labels_)
# TODO-END
assert len(inertia) == 9 and all(a > b for a, b in zip(inertia, inertia[1:]))
print({k: round(v, 3) for k, v in sil.items()})

# %%
plt.plot(range(1, 10), inertia, marker="o")
plt.xlabel("number of clusters (K)")
plt.ylabel("inertia (SSE)")
plt.show()
best_k = max(sil, key=sil.get)
print("silhouette 최대 K =", best_k)

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 스케일링을 하지 않으면 군집 결과가 어떻게 왜곡될 수 있을까?
# 2. 엘보우와 실루엣이 서로 다른 K 를 가리키면 어떻게 결정할까?
# 3. K-평균의 "평균"은 무엇의 평균인가? (군집에 속한 점들의 좌표 평균 = 중심점)
