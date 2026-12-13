# %% [markdown]
# # B05-L01 · 펭귄 종 분류 - K-최근접 이웃(KNN)
#
# **목표**: 결측치 처리 → 인코딩 → 학습/테스트 분할 → 스케일링 → KNN 학습 → 평가의 지도학습 표준 흐름을 처음부터 끝까지 수행하고, KNN 에서 스케일링이 왜 중요한지 확인한다.
#
# **소요 시간**: 약 25분

# %%
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score

from labenv import data_path

np.random.seed(42)

# %% [markdown]
# ## Step 1. 데이터 불러오기와 결측치 처리
#
# 펭귄 데이터(`sns.load_dataset("penguins")` 와 동일한 내용)를 읽고 shape, 결측치 개수, 종별 개수를 확인한 뒤 결측 행을 삭제한다.

# %%
df = pd.read_csv(data_path("ml1_penguins.csv"))
print(df.shape)
df.info()
print(df["species"].value_counts())
print(df.isnull().sum(axis=0))

# %%
# TODO-START: 결측치가 있는 행을 삭제하고 df 에 다시 저장
df = df.dropna()
# TODO-END
print(df.shape)
assert df.shape == (333, 7)
assert df.isnull().sum().sum() == 0

# %% [markdown]
# ## Step 2. 시각화와 레이블 인코딩
#
# 산점도로 종별 분포를 본 뒤, 범주형 컬럼을 숫자로 바꾼다. 현재 배포되는 penguins 데이터의 `sex` 값은 `FEMALE`/`MALE`(대문자)이다.

# %%
sns.set_style("darkgrid")
sns.scatterplot(x="bill_length_mm", y="bill_depth_mm", data=df, hue="species")
plt.show()

# %%
# TODO-START: species(Adelie=0, Chinstrap=1, Gentoo=2), island(Biscoe=0, Dream=1, Torgersen=2), sex(FEMALE=0, MALE=1) 를 map 으로 숫자 변환
df["species"] = df["species"].map({"Adelie": 0, "Chinstrap": 1, "Gentoo": 2})
df["island"] = df["island"].map({"Biscoe": 0, "Dream": 1, "Torgersen": 2})
df["sex"] = df["sex"].map({"FEMALE": 0, "MALE": 1})
# TODO-END
print(df.isnull().sum().sum(), df.dtypes.unique())
assert df.isnull().sum().sum() == 0, "map 의 키가 실제 값과 다르면 NaN 이 생깁니다"
df.head()

# %% [markdown]
# ## Step 3. 특성/타깃 분리, 분할, 스케일링
#
# 스케일러는 **학습 데이터로만 `fit`** 하고 테스트 데이터에는 `transform` 만 적용한다(데이터 누수 방지).

# %%
X = df.drop(["species"], axis=1)
y = df["species"]

# TODO-START: test_size=20, random_state=42 로 학습/테스트 분할
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=20, random_state=42)
# TODO-END
print(X_train.shape, X_test.shape)
assert X_train.shape == (313, 6) and X_test.shape == (20, 6)

# %%
# TODO-START: StandardScaler 를 X_train 으로 fit_transform, X_test 는 transform
sc = StandardScaler()
X_train_s = sc.fit_transform(X_train)
X_test_s = sc.transform(X_test)
# TODO-END
print(X_train_s[:3].round(3))
assert abs(X_train_s.mean(axis=0)).max() < 1e-8

# %% [markdown]
# ## Step 4. KNN 학습·예측·평가
#
# `n_neighbors=3` 으로 학습하고 혼동행렬(confusion matrix)과 정확도/정밀도/재현율(macro 평균)을 계산한다.

# %%
# TODO-START: KNeighborsClassifier(n_neighbors=3) 를 스케일링된 학습 데이터로 fit 하고 테스트 데이터로 predict
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train_s, y_train)
y_pred = knn.predict(X_test_s)
# TODO-END
print(y_pred)
print("정답 개수:", (y_test.values == y_pred).sum(), "/ 20")

# %%
cf = confusion_matrix(y_test, y_pred)
print(cf)
s = sns.heatmap(cf, annot=True, fmt="d", cmap="Blues", cbar=False)
s.set(xlabel="Prediction", ylabel="Actual")
plt.show()

acc = accuracy_score(y_test, y_pred)
pre = precision_score(y_test, y_pred, average="macro")
rec = recall_score(y_test, y_pred, average="macro")
print(f"accuracy={acc:.4f} precision(macro)={pre:.4f} recall(macro)={rec:.4f}")
assert cf.trace() == (y_test.values == y_pred).sum()

# %% [markdown]
# ## Step 5. 스케일링 효과와 k 값 비교
#
# 같은 분할로 **스케일링 전/후**, 그리고 k 값을 바꿔 정확도를 비교한다. `body_mass_g`(수천) 같은 큰 단위의 특성이 거리를 지배하는지 확인한다.

# %%
rows = []
for k in [1, 3, 5, 7, 9]:
    raw = KNeighborsClassifier(n_neighbors=k).fit(X_train, y_train).score(X_test, y_test)
    scaled = KNeighborsClassifier(n_neighbors=k).fit(X_train_s, y_train).score(X_test_s, y_test)
    rows.append({"k": k, "스케일링 전": raw, "스케일링 후": scaled})
res = pd.DataFrame(rows).set_index("k")
print(res)
res.plot(marker="o", title="KNN accuracy by k")
plt.show()

# %%
# TODO-START: k=3 일 때 스케일링 전/후 정확도를 각각 변수에 저장
acc_raw = res.loc[3, "스케일링 전"]
acc_scaled = res.loc[3, "스케일링 후"]
# TODO-END
print(acc_raw, acc_scaled)
assert acc_scaled > acc_raw

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. KNN 은 왜 학습(fit)이 빠르고 예측(predict)이 느릴까? (사례기반 학습)
# 2. 스케일링을 하지 않았을 때 정확도가 낮아진 이유를 "거리 계산"과 연결해 설명해 보자.
# 3. `island` 를 0/1/2 로 인코딩하면 어떤 가정이 숨어 있을까? (One-Hot 인코딩과 비교)
