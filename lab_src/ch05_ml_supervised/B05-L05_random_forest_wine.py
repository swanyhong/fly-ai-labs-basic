# %% [markdown]
# # B05-L05 · 와인 색상 분류 - 랜덤 포레스트
#
# **목표**: 중복 데이터를 올바르게 제거하고(`~duplicated`), 층화 분할(`stratify`)로 랜덤 포레스트를 학습·평가하며, 단일 결정 트리와 비교하고 특성 중요도를 해석한다.
#
# **소요 시간**: 약 20분

# %%
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

from labenv import data_path, SMOKE

np.random.seed(42)

# %% [markdown]
# ## Step 1. 데이터 불러오기와 중복 확인
#
# UCI 레드/화이트 와인 품질 데이터에서 만든 `ml1_winequality.csv`(3,200행, 마지막 컬럼 `label` = red/white)를 사용한다.

# %%
wine = pd.read_csv(data_path("ml1_winequality.csv"))
print(wine.shape)
wine.info()
wine.head()

# %%
dup = wine.duplicated(keep="last")
print("중복으로 표시된 행:", dup.sum())

# TODO-START: 중복 행 중 마지막 하나만 남기고 제거한 DataFrame 을 df 에 저장 (~dup 로 필터링하고 .copy())
df = wine[~dup].copy()
# TODO-END
print(df.shape)
assert df.shape == (2844, 13), "wine[wine.duplicated()] 는 '중복된 행만' 고르므로 ~ 가 필요합니다"
print(df["label"].value_counts())

# %%
sns.countplot(x="label", data=df)
plt.show()

# %% [markdown]
# ## Step 2. 레이블 인코딩과 층화 분할
#
# `stratify=y` 는 학습/테스트 세트의 클래스 비율을 원본과 같게 유지한다.

# %%
# TODO-START: label 을 red=0, white=1 로 변환하고, 마지막 컬럼 직전까지를 X, 마지막 컬럼을 y 로 분리
df["label"] = df["label"].map({"red": 0, "white": 1})
X = df.iloc[:, :-1]
y = df.iloc[:, -1]
# TODO-END
assert X.shape == (2844, 12) and set(y.unique()) == {0, 1}

# %%
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)
print("Train : ", X_train.shape, y_train.shape)
print("Test : ", X_test.shape, y_test.shape)
print(y_train.mean().round(3), y_test.mean().round(3))

# %% [markdown]
# ## Step 3. 랜덤 포레스트 학습과 평가
#
# 랜덤 포레스트는 **부트스트랩 샘플 + 노드마다 무작위 특성 부분집합**으로 서로 다른 트리를 여러 개 만들어 투표한다(기본 100개). 거리 기반이 아니므로 스케일링은 필요 없다.

# %%
# TODO-START: RandomForestClassifier(n_jobs=-1, random_state=42) 학습 후 테스트 예측
clf = RandomForestClassifier(n_jobs=-1, random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)
# TODO-END
print(len(clf.estimators_), "개의 트리")
assert accuracy_score(y_test, y_pred) > 0.97

# %%
def print_scores(y_true, y_pred):
    print("accuracy_score: {0:.4f}".format(accuracy_score(y_true, y_pred)))
    print("precision_score: {0:.4f}".format(precision_score(y_true, y_pred)))
    print("recall_score: {0:.4f}".format(recall_score(y_true, y_pred)))
    print("f1_score: {0:.4f}".format(f1_score(y_true, y_pred)))


print_scores(y_test, y_pred)
cfm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(5, 5))
ax = sns.heatmap(cfm, annot=True, fmt="d", cmap="Blues", cbar=False)
ax.set_ylabel("Actual Class")
ax.set_xlabel("Predicted Class")
plt.show()

# %% [markdown]
# ## Step 4. 단일 결정 트리와 비교

# %%
# TODO-START: 같은 데이터로 DecisionTreeClassifier(random_state=42) 를 학습하고 테스트 정확도를 dt_acc 에 저장
dt = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
dt_acc = dt.score(X_test, y_test)
# TODO-END
rf_acc = accuracy_score(y_test, y_pred)
print(f"Decision Tree: {dt_acc:.4f} / Random Forest: {rf_acc:.4f}")
assert rf_acc >= dt_acc

# %% [markdown]
# ## Step 5. 특성 중요도
#
# `feature_importances_` 는 학습 데이터에서의 불순도 감소 기여도(합 1)로, 값이 많은 연속형 특성에 치우칠 수 있다. 테스트 데이터에서 특성을 섞어 점수 하락을 재는 **permutation importance** 와 함께 본다.

# %%
imp = pd.Series(clf.feature_importances_, index=X.columns).sort_values()
perm = permutation_importance(clf, X_test, y_test, n_repeats=5, random_state=42, n_jobs=-1)
perm_s = pd.Series(perm.importances_mean, index=X.columns).reindex(imp.index)
pd.DataFrame({"impurity": imp, "permutation": perm_s}).plot.barh(figsize=(8, 6))
plt.show()
print(imp.sort_values(ascending=False).head(3).round(3))
assert abs(imp.sum() - 1) < 1e-9

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 교재처럼 `wine[wine.duplicated(keep="last")]` 를 쓰면 어떤 데이터만 남을까? 왜 데이터가 (교재에서는 492행, 이 데이터에서는 356행으로) 급격히 줄어들까?
# 2. 랜덤 포레스트가 단일 결정 트리보다 과대적합에 강한 이유를 "배깅"과 "특성 무작위 선택"으로 설명해 보자.
# 3. `quality` 를 특성에서 제외해도 성능은 거의 같다. 중요도가 낮은 특성을 제거하는 것이 항상 좋은가?
