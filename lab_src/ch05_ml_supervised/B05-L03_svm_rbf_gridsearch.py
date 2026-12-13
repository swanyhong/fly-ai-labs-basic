# %% [markdown]
# # B05-L03 · RBF 커널과 GridSearchCV
#
# **목표**: RBF 커널 SVM 의 `C`, `gamma` 가 결정 경계 복잡도(과대/과소적합)에 미치는 영향을 확인하고, `GridSearchCV` 로 하이퍼파라미터를 교차 검증으로 탐색한다.
#
# **소요 시간**: 약 25분

# %%
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

from labenv import SMOKE

np.random.seed(42)

# %% [markdown]
# ## Step 1. 데이터 준비 (L02 와 동일)

# %%
cancer = datasets.load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    cancer.data, cancer.target, test_size=0.2, random_state=42)
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)
print(X_train.shape, X_test.shape)


def print_scores(y_true, y_pred):
    print("accuracy_score : {0:.4f}".format(accuracy_score(y_true, y_pred)))
    print("precision_score: {0:.4f}".format(precision_score(y_true, y_pred)))
    print("recall_score   : {0:.4f}".format(recall_score(y_true, y_pred)))


# %% [markdown]
# ## Step 2. RBF 커널 SVM (gamma=0.01, C=100)
#
# - `C`: 오분류 허용 정도의 **역수 성격**. 클수록 마진 위반을 덜 허용(복잡한 경계, 과대적합 위험), 작을수록 규제가 강함.
# - `gamma`: RBF 커널의 영향 반경의 **역수 성격**. 클수록 각 샘플의 영향이 좁아져 경계가 구불구불해짐.

# %%
# TODO-START: SVC(kernel="rbf", gamma=0.01, C=100) 로 학습하고 테스트 예측
svc = SVC(kernel="rbf", gamma=0.01, C=100)
svc.fit(X_train, y_train)
y_pred = svc.predict(X_test)
# TODO-END
print_scores(y_test, y_pred)
assert accuracy_score(y_test, y_pred) > 0.9

# %% [markdown]
# ## Step 3. gamma 가 커지면? (학습/테스트 정확도 비교)

# %%
rows = []
for g in [0.001, 0.01, 0.1, 1, 10]:
    m = SVC(kernel="rbf", gamma=g, C=1).fit(X_train, y_train)
    rows.append({"gamma": g, "train": m.score(X_train, y_train), "test": m.score(X_test, y_test)})
gdf = pd.DataFrame(rows).set_index("gamma")
print(gdf.round(4))
gdf.plot(marker="o", logx=True, title="RBF SVM (C=1): gamma vs accuracy")
plt.show()

# %%
# TODO-START: gamma=10 인 모델의 train - test 정확도 차이를 gap 에 저장
gap = gdf.loc[10, "train"] - gdf.loc[10, "test"]
# TODO-END
print(f"gamma=10 train-test gap = {gap:.4f}")
assert gap > 0.1, "gamma 가 너무 크면 학습 데이터에 과대적합된다"

# %% [markdown]
# ## Step 4. GridSearchCV
#
# 학습 데이터에서 3-겹 교차검증(`cv=3`)으로 `C` × `gamma` 25개 조합을 평가한다. **테스트 데이터는 탐색에 쓰지 않는다.**

# %%
param_grid = {"C": [0.1, 1, 10, 100, 1000],
              "gamma": [1, 0.1, 0.01, 0.001, 0.0001],
              "kernel": ["rbf"]}
# TODO-START: GridSearchCV(SVC(), param_grid, refit=True, cv=3) 를 만들어 학습 데이터로 fit
grid = GridSearchCV(SVC(), param_grid, refit=True, cv=3)
grid.fit(X_train, y_train)
# TODO-END
print(grid.best_params_)
print(grid.best_estimator_)
print(f"best cv score: {grid.best_score_:.4f}")
assert set(grid.best_params_) == {"C", "gamma", "kernel"}

# %%
res = pd.DataFrame(grid.cv_results_).pivot_table(
    index="param_C", columns="param_gamma", values="mean_test_score")
sns.heatmap(res.astype(float), annot=True, fmt=".3f", cmap="YlGnBu")
plt.title("CV accuracy (C x gamma)")
plt.show()

# %% [markdown]
# ## Step 5. 최적 모델로 테스트 평가
#
# `refit=True` 이므로 `grid.predict` 는 최적 조합으로 **학습 데이터 전체에 다시 학습한** 모델을 사용한다.

# %%
y_pred_grid = grid.predict(X_test)
print_scores(y_test, y_pred_grid)
cf = confusion_matrix(y_test, y_pred_grid)
s = sns.heatmap(cf, annot=True, fmt="d", cmap="Blues", cbar=False)
s.set_ylabel("Actual Class")
s.set_xlabel("Predicted Class")
plt.show()
assert accuracy_score(y_test, y_pred_grid) >= 0.95

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `gamma` 와 `C` 를 모두 크게 하면 왜 과대적합 위험이 커질까?
# 2. 교차검증 점수(0.969)와 테스트 점수(0.974)가 다른 이유는? 테스트 데이터로 파라미터를 고르면 어떤 문제가 생길까?
# 3. 이 그리드에서 `gamma=1` 열의 점수가 낮은 이유를 Step 3 표와 연결해 설명해 보자.
