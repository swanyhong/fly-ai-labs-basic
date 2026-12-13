# %% [markdown]
# # B05-L02 · 유방암 진단 - 선형 SVM
#
# **목표**: Breast Cancer 데이터를 DataFrame 으로 다루고, 스케일링한 뒤 선형 커널 SVM 으로 분류하며 혼동행렬과 정밀도/재현율의 의미(양성 클래스가 무엇인지)를 해석한다.
#
# **소요 시간**: 약 25분

# %%
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix, classification_report)

from labenv import SMOKE

np.random.seed(42)

# %% [markdown]
# ## Step 1. 데이터 준비
#
# `load_breast_cancer()` 는 `Bunch` 객체를 반환한다. 특성(`data`)과 타깃(`target`)을 DataFrame 으로 만들고, **타깃 0/1 이 무엇을 뜻하는지** 반드시 확인한다.

# %%
cancer = datasets.load_breast_cancer()
print(cancer.keys())
print(cancer.target_names)  # 0 -> malignant(악성), 1 -> benign(양성)

# %%
# TODO-START: cancer.data 와 feature_names 로 dfX, cancer.target 으로 dfy(컬럼명 'target') DataFrame 생성
dfX = pd.DataFrame(cancer.data, columns=cancer.feature_names)
dfy = pd.DataFrame(cancer.target, columns=["target"])
# TODO-END
print("features :", dfX.shape)
print("label :", dfy.shape)
assert dfX.shape == (569, 30) and dfy.shape == (569, 1)
print(dfX.isnull().sum().sum(), "개 결측치")
print(dfy["target"].value_counts())

# %% [markdown]
# ## Step 2. 분할과 스케일링
#
# SVM 은 특성 간 거리(내적)에 기반하므로 **스케일링이 필수에 가깝다**. 학습 데이터로만 `fit` 한다.

# %%
X_train, X_test, y_train, y_test = train_test_split(dfX, dfy, test_size=0.2, random_state=42)
print(X_train.shape, X_test.shape)

# TODO-START: StandardScaler 로 X_train 은 fit_transform, X_test 는 transform; y 는 1차원 배열(ravel)로 변환
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)
y_train = y_train.values.ravel()
y_test = y_test.values.ravel()
# TODO-END
assert X_train.shape == (455, 30) and y_train.shape == (455,)
assert abs(X_train.mean()) < 1e-8

# %% [markdown]
# ## Step 3. 선형 SVM 학습과 예측
#
# `kernel="linear"` 로 학습한다. `n_support_` 는 클래스별 **서포트 벡터** 개수이다.

# %%
# TODO-START: SVC(kernel="linear") 로 학습하고 X_test 를 예측해 y_pred 에 저장
svc = SVC(kernel="linear")
svc.fit(X_train, y_train)
y_pred = svc.predict(X_test)
# TODO-END
print(y_pred[:20])
print("서포트 벡터 수(클래스별):", svc.n_support_)
assert y_pred.shape == y_test.shape

# %% [markdown]
# ## Step 4. 평가 지표와 혼동행렬

# %%
def print_scores(y_true, y_pred):
    print("accuracy_score : {0:.4f}".format(accuracy_score(y_true, y_pred)))
    print("precision_score: {0:.4f}".format(precision_score(y_true, y_pred)))
    print("recall_score   : {0:.4f}".format(recall_score(y_true, y_pred)))
    print("f1_score       : {0:.4f}".format(f1_score(y_true, y_pred)))


print_scores(y_test, y_pred)

# %%
cf = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(5, 5))
s = sns.heatmap(cf, annot=True, fmt="d", cmap="Blues", cbar=False,
                xticklabels=cancer.target_names, yticklabels=cancer.target_names)
s.set(xlabel="Predicted", ylabel="Actual")
plt.show()
print(classification_report(y_test, y_pred, target_names=cancer.target_names))

# %%
# TODO-START: 혼동행렬 cf 에서 TN, FP, FN, TP 를 꺼내고(cf.ravel()), 양성(1=benign) 기준 정밀도/재현율을 직접 계산
tn, fp, fn, tp = cf.ravel()
precision_manual = tp / (tp + fp)
recall_manual = tp / (tp + fn)
# TODO-END
print(tn, fp, fn, tp)
assert np.isclose(precision_manual, precision_score(y_test, y_pred))
assert np.isclose(recall_manual, recall_score(y_test, y_pred))

# %% [markdown]
# ## Step 5. 스케일링 없이 학습하면?
#
# 스케일링하지 않은 원본 특성으로 **RBF(기본) 커널** SVM 을 학습해 비교한다. (`mean area` 는 수백~수천, `mean smoothness` 는 0.1 안팎이다.)

# %%
X_tr_raw, X_te_raw, y_tr_raw, y_te_raw = train_test_split(
    dfX, dfy.values.ravel(), test_size=0.2, random_state=42)
raw_acc = SVC().fit(X_tr_raw, y_tr_raw).score(X_te_raw, y_te_raw)
print(f"스케일링 없음 RBF 정확도: {raw_acc:.4f}")
print(f"스케일링 + linear 정확도: {accuracy_score(y_test, y_pred):.4f}")

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 이 데이터에서 `1` 은 양성(benign)이다. 암 진단에서 "악성을 놓치지 않는 것"이 중요하다면 어느 클래스를 양성(`pos_label`)으로 두고 어떤 지표를 봐야 할까?
# 2. 마진(margin)과 서포트 벡터는 무엇이며, 서포트 벡터가 아닌 샘플을 지워도 결정 경계가 변하지 않는 이유는?
# 3. 정확도만으로 평가하면 위험한 상황은 언제인가?
