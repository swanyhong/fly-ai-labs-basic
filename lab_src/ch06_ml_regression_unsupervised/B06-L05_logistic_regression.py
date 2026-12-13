# %% [markdown]
# # B06-L05 · 로지스틱 회귀로 당뇨병 이진 분류
#
# **목표**: 결측치(0) 처리 → 분할·표준화 → `LogisticRegression` 학습 → 정확도·정밀도·재현율·F1·ROC-AUC 로 평가한다.
#
# **소요시간**: 25분

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             roc_curve, roc_auc_score, confusion_matrix)
from labenv import data_path

# %% [markdown]
# ## Step 1. 데이터 확인 (Practice 9-1)
#
# 로지스틱 회귀는 이름은 '회귀'지만 **확률을 예측해 범주를 정하는 분류 알고리즘**이다. `Outcome` 은 0/1 이다.

# %%
diabetes = pd.read_csv(data_path("ml2_diabetes.csv"))
diabetes.info()
print(diabetes["Outcome"].value_counts())

# %% [markdown]
# ## Step 2. 0 값 이상치 처리
#
# 생물학적으로 0 이 될 수 없는 5개 피처의 0 은 결측이다. 0 → `NaN` 으로 바꾼 뒤 평균/중앙값으로 채운다.
# (교재의 `np.NaN` 은 NumPy 2 에서 삭제되어 `np.nan`, `fillna(inplace=True)` 의 체인 방식은 Pandas 3 에서 동작하지 않아 대입 방식으로 바꿨다.)

# %%
cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
print((diabetes[cols] == 0).sum())

# %%
# TODO-START: cols 의 0 을 np.nan 으로 바꾼 df 를 만들고, Glucose/BloodPressure 는 평균, 나머지는 중앙값으로 채운 뒤 diabetes[cols] 에 대입
df = diabetes[cols].replace(0, np.nan)
for c in ["Glucose", "BloodPressure"]:
    df[c] = df[c].fillna(df[c].mean())
for c in ["SkinThickness", "Insulin", "BMI"]:
    df[c] = df[c].fillna(df[c].median())
diabetes[cols] = df
# TODO-END
assert diabetes.isnull().sum().sum() == 0
assert (diabetes[cols] == 0).sum().sum() == 0

# %% [markdown]
# ## Step 3. 분할과 스케일링
#
# 클래스 비율을 유지(`stratify=y`)하며 8:2 로 나눈다. 스케일러는 **학습 데이터로만 fit** 한다.

# %%
# TODO-START: X, y 분리 후 test_size=0.2, stratify=y, random_state=42 로 분할하고, StandardScaler 를 X_train 에 fit_transform, X_test 에 transform
X = diabetes.iloc[:, :-1]
y = diabetes.iloc[:, -1]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)
# TODO-END
y_train, y_test = y_train.values, y_test.values
print(X_train.shape, X_test.shape)
assert X_train.shape == (614, 8) and X_test.shape == (154, 8)

# %% [markdown]
# ## Step 4. 학습과 예측

# %%
# TODO-START: LogisticRegression(random_state=42) 학습 후 y_proba(양성 확률, 1열)와 y_pred 계산
lr = LogisticRegression(random_state=42)
lr.fit(X_train, y_train)
y_proba = lr.predict_proba(X_test)[:, 1]
y_pred = lr.predict(X_test)
# TODO-END
print(y_pred[:20])
assert ((y_pred == 1) == (y_proba >= 0.5)).all()

# %% [markdown]
# ## Step 5. 평가지표와 ROC 곡선
#
# 정밀도 = TP/(TP+FP), 재현율 = TP/(TP+FN), F1 = 둘의 조화평균. ROC 곡선은 임계값을 바꿀 때의 FPR(x)-TPR(y)이며 AUC 가 1에 가까울수록 좋다.
# 교재의 `plot_roc_curve` 는 정의되지 않은 함수라 직접 그린다.

# %%
# TODO-START: accuracy, precision, recall, f1, auc(roc_auc_score) 를 계산해 scores 딕셔너리에 저장
scores = {
    "accuracy": accuracy_score(y_test, y_pred),
    "precision": precision_score(y_test, y_pred),
    "recall": recall_score(y_test, y_pred),
    "f1": f1_score(y_test, y_pred),
    "auc": roc_auc_score(y_test, y_proba),
}
# TODO-END
print({k: round(v, 4) for k, v in scores.items()})
print(confusion_matrix(y_test, y_pred))
assert 0.7 < scores["accuracy"] < 0.9 and 0.75 < scores["auc"] < 0.95

# %%
fper, tper, thresholds = roc_curve(y_test, y_proba)
plt.plot(fper, tper, label=f"AUC={scores['auc']:.3f}")
plt.plot([0, 1], [0, 1], "k--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend()
plt.show()

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 당뇨 환자를 놓치지 않는 것이 중요하다면 정밀도와 재현율 중 무엇을 우선할까? 임계값은 어떻게 바꿀까?
# 2. 로지스틱 회귀가 '회귀'라는 이름이지만 분류에 쓰이는 이유는?
# 3. 결측 대체를 분할 전에 하면 어떤 문제가 있을까?
