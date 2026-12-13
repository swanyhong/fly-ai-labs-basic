# %% [markdown]
# # B06-L02 · PCA 차원 축소와 분류 비교
#
# **목표**: 붓꽃 데이터를 표준화 후 PCA 로 2차원으로 줄이고, 설명 분산 비율을 확인하며 축소 전/후 분류 성능을 비교한다.
#
# **소요시간**: 15분

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn import datasets
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score

# %% [markdown]
# ## Step 1. 데이터 준비 (Practice 7-1)

# %%
iris = datasets.load_iris()
dfX = pd.DataFrame(data=iris.data, columns=iris.feature_names)
dfY = pd.DataFrame(data=iris.target, columns=["species"])
df = pd.concat([dfX, dfY], axis=1)
X = df.iloc[:, :-1]
y = df.iloc[:, -1]
X.head()

# %% [markdown]
# ## Step 2. 표준화 + PCA
#
# PCA 는 분산을 최대로 보존하는 축을 찾으므로 스케일의 영향을 크게 받는다. 먼저 `StandardScaler` 로 표준화한 뒤 2개의 주성분을 구한다.

# %%
# TODO-START: StandardScaler 로 X 를 표준화(X_std)한 뒤 PCA(n_components=2) 로 fit_transform 하여 X2 에 저장
X_std = StandardScaler().fit_transform(X)
pca = PCA(n_components=2)
X2 = pca.fit_transform(X_std)
# TODO-END
pc = pd.DataFrame(X2, columns=["PC_1", "PC_2"])
assert pc.shape == (150, 2)
pc.head()

# %%
sns.scatterplot(x=pc["PC_1"], y=pc["PC_2"], hue=y.values, palette="tab10")
plt.show()

# %% [markdown]
# ## Step 3. 설명 분산 비율
#
# `explained_variance_ratio_` 는 각 주성분이 **원래 데이터 분산의 몇 %** 를 설명하는지 알려 준다. 합이 높을수록 정보 손실이 적다.

# %%
# TODO-START: pca.explained_variance_ratio_ 를 evr 에 저장하고 합계를 total 에 저장
evr = pca.explained_variance_ratio_
total = evr.sum()
# TODO-END
print(evr.round(4), round(total, 4))
assert 0.9 < total < 1.0

# %% [markdown]
# ## Step 4. 축소 전/후 분류 비교 (Practice 7-2)
#
# 교재는 PCA 결과가 아닌 원본 `X` 를 분할했다. 여기서는 **원본 4차원**과 **PCA 2차원** 을 같은 방식으로 비교한다.
# 3개 클래스이므로 정밀도·재현율은 `average="macro"` 를 지정해야 한다(기본 `binary` 는 오류).
# (참고: 전체 데이터에 PCA 를 fit 한 뒤 분할하면 엄밀히는 정보 누수이므로, 실무에서는 Pipeline 으로 학습 데이터에만 fit 한다.)

# %%
def print_scores(y_true, y_pred):
    print("accuracy :", round(accuracy_score(y_true, y_pred), 4))
    print("precision:", round(precision_score(y_true, y_pred, average="macro"), 4))
    print("recall   :", round(recall_score(y_true, y_pred, average="macro"), 4))

res = {}
# TODO-START: 입력 {"original": X, "pca": X2} 각각에 대해 train_test_split(test_size=0.2, random_state=42), DecisionTreeClassifier(random_state=42) 학습, 예측 후 정확도를 res 에 저장
for name, data in {"original": X, "pca": X2}.items():
    Xtr, Xte, ytr, yte = train_test_split(data, y, test_size=0.2, random_state=42)
    clf = DecisionTreeClassifier(random_state=42).fit(Xtr, ytr)
    pred = clf.predict(Xte)
    print(name)
    print_scores(yte, pred)
    res[name] = accuracy_score(yte, pred)
# TODO-END
assert set(res) == {"original", "pca"} and all(v > 0.8 for v in res.values())

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 표준화 없이 PCA 를 하면 어떤 변수가 주성분을 지배할까?
# 2. 주성분 2개가 분산의 몇 %를 설명했나? 나머지는 버려도 될까?
# 3. Feature selection 과 Feature extraction(PCA)의 차이는?
