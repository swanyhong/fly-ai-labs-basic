# %% [markdown]
# # B05-L04 · 붓꽃 분류 - 결정 트리
#
# **목표**: 결정 트리를 학습하고 `plot_tree` 로 시각화하며, 불순도(지니)와 `max_depth` 가 트리 복잡도·과대적합에 미치는 영향, 스케일링이 필요 없는 이유를 확인한다.
#
# **소요 시간**: 약 15분

# %%
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

np.random.seed(42)

# %% [markdown]
# ## Step 1. 데이터 준비와 분할
#
# 결정 트리는 한 번에 **특성 하나의 임계값**으로만 나누므로 스케일링이 필요 없다. (결측치는 범주형 인코딩과 함께 별도로 고려해야 한다.)

# %%
iris = datasets.load_iris()
# TODO-START: iris.data/feature_names 로 dfX, iris.target 으로 dfy('target') 를 DataFrame 으로 만들기
dfX = pd.DataFrame(iris.data, columns=iris.feature_names)
dfy = pd.DataFrame(iris.target, columns=["target"])
# TODO-END
print("features :", dfX.shape)
print("label :", dfy.shape)
assert dfX.shape == (150, 4)
dfX.head()

# %%
X_train, X_test, y_train, y_test = train_test_split(dfX, dfy, test_size=0.2, random_state=42)
print(X_train.shape, X_test.shape)
print(y_train.shape, y_test.shape)

X_train = X_train.values
X_test = X_test.values
y_train = y_train.values.flatten()
y_test = y_test.values.flatten()
assert X_train.shape == (120, 4) and y_test.shape == (30,)

# %% [markdown]
# ## Step 2. 제한 없는 트리 학습과 시각화
#
# 노드 상자의 `gini` 는 지니 불순도, `samples` 는 노드의 샘플 수, `value` 는 클래스별 샘플 수, `class` 는 다수 클래스이다.

# %%
# TODO-START: DecisionTreeClassifier(random_state=42) 로 학습 후 y_pred 예측
dtc = DecisionTreeClassifier(random_state=42)
dtc.fit(X_train, y_train)
y_pred = dtc.predict(X_test)
# TODO-END
print(y_pred)
print("깊이:", dtc.get_depth(), "리프 수:", dtc.get_n_leaves())
assert dtc.get_depth() >= 3

# %%
plt.figure(figsize=(10, 8))
plot_tree(dtc, feature_names=iris.feature_names, class_names=iris.target_names, filled=True)
plt.show()

# %% [markdown]
# ## Step 3. 평가

# %%
def print_scores(y_true, y_pred):
    print("accuracy_score : {0:.4f}".format(accuracy_score(y_true, y_pred)))
    print("precision_score: {0:.4f}".format(precision_score(y_true, y_pred, average="macro")))
    print("recall_score   : {0:.4f}".format(recall_score(y_true, y_pred, average="macro")))


cf = confusion_matrix(y_test, y_pred)
ax = sns.heatmap(cf, annot=True, fmt="d", cmap="Blues", cbar=False)
ax.set_ylabel("Actual Class")
ax.set_xlabel("Predicted Class")
plt.show()
print_scores(y_test, y_pred)
assert accuracy_score(y_test, y_pred) > 0.9

# %% [markdown]
# ## Step 4. max_depth 로 복잡도 제한
#
# `max_depth=3` 트리를 학습하고 시각화한다. 이어서 깊이별 학습/테스트 정확도와 5-겹 교차검증 점수를 비교한다.

# %%
# TODO-START: max_depth=3, random_state=42 트리를 학습해 dtc3 에 저장하고 테스트 예측
dtc3 = DecisionTreeClassifier(max_depth=3, random_state=42)
dtc3.fit(X_train, y_train)
y_pred3 = dtc3.predict(X_test)
# TODO-END
plt.figure(figsize=(10, 6))
plot_tree(dtc3, feature_names=iris.feature_names, class_names=iris.target_names, filled=True)
plt.show()
print_scores(y_test, y_pred3)
assert dtc3.get_depth() <= 3

# %%
rows = []
for d in [1, 2, 3, 4, None]:
    m = DecisionTreeClassifier(max_depth=d, random_state=42).fit(X_train, y_train)
    cv = cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=42), dfX.values, dfy.values.ravel(), cv=5).mean()
    rows.append({"max_depth": str(d), "train": m.score(X_train, y_train), "test": m.score(X_test, y_test), "cv5": cv})
print(pd.DataFrame(rows).set_index("max_depth").round(3))

# %% [markdown]
# ## Step 5. 특성 중요도
#
# `feature_importances_` 는 각 특성이 불순도 감소에 기여한 정도(합계 1)이다. 학습 데이터 기준이므로 해석에 주의한다.

# %%
imp = pd.Series(dtc3.feature_importances_, index=iris.feature_names).sort_values()
imp.plot.barh(title="Decision Tree (max_depth=3) feature importances")
plt.show()
print(imp.round(3))
assert abs(imp.sum() - 1) < 1e-9

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `max_depth=1` 일 때 정확도가 크게 떨어진 이유는? (과소적합)
# 2. 테스트 정확도가 1.0 이어도 모델이 완벽하다고 말할 수 없는 이유는? (30개 샘플, 교차검증)
# 3. 지니 불순도 0 인 리프는 무엇을 의미하며, 깊이를 제한하지 않으면 어떤 위험이 있는가?
