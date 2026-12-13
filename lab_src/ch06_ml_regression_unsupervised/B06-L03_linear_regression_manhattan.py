# %% [markdown]
# # B06-L03 · 다변량 선형 회귀: 맨해튼 임대료 예측
#
# **목표**: 상관 분석으로 피처를 고르고 `LinearRegression` 을 학습한 뒤 MSE·RMSE·MAE·R² 로 평가한다.
#
# **소요시간**: 20분

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from labenv import data_path

# %% [markdown]
# ## Step 1. 데이터 확인 (Practice 8-1)

# %%
manhattan = pd.read_csv(data_path("ml2_manhattan.csv"))
manhattan.info()
manhattan.head()

# %% [markdown]
# ## Step 2. 상관 관계
#
# 문자열 컬럼(`neighborhood`, `borough`)이 있으므로 `numeric_only=True` 가 필요하다(Pandas 3.x 에서는 지정하지 않으면 오류).
# 상관계수는 **선형 관계의 강도**일 뿐 인과가 아니며, `rental_id` 같은 식별자의 상관은 의미가 없다.

# %%
# TODO-START: manhattan.corr(numeric_only=True) 에서 'rent' 컬럼을 내림차순 정렬하여 rent_corr 에 저장
corr_matrix = manhattan.corr(numeric_only=True)
rent_corr = corr_matrix["rent"].sort_values(ascending=False)
# TODO-END
print(rent_corr)
assert rent_corr.index[0] == "rent" and rent_corr.index[1] == "size_sqft"

# %%
plt.figure(figsize=(12, 6))
plt.bar(rent_corr.index, rent_corr.values)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Step 3. 피처 선택과 분할, 학습
#
# 상관이 높은 7개 피처를 쓴다. 7:3 으로 분할(`random_state=42`)하고 학습 데이터로만 `fit` 한다.

# %%
# TODO-START: 7개 피처 X, 타깃 y(rent) 를 만들고 test_size=0.3, random_state=42 로 분할
features = ["size_sqft", "bathrooms", "bedrooms", "floor", "has_washer_dryer", "has_dishwasher", "has_elevator"]
X = manhattan[features]
y = manhattan[["rent"]]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
# TODO-END
assert X_train.shape == (2477, 7) and X_test.shape == (1062, 7)

# %%
# TODO-START: LinearRegression 을 X_train, y_train 으로 학습
lr = LinearRegression()
lr.fit(X_train, y_train)
# TODO-END
print("coef     :", lr.coef_.round(2))
print("intercept:", lr.intercept_.round(2))
assert lr.coef_.shape == (1, 7)

# %% [markdown]
# ## Step 4. 평가
#
# - MSE = 평균((y-ŷ)²), RMSE = √MSE (타깃과 같은 단위), MAE = 평균|y-ŷ|
# - R² = 1 - SSE/SST (1에 가까울수록 좋고, 평균 예측이면 0, 더 나쁘면 음수 가능)
# - 교재 코드에는 `y_pred` 계산 줄이 빠져 있어 추가했다.

# %%
# TODO-START: X_test 로 y_pred 를 예측하고 mse, rmse, mae, r2 를 계산
y_pred = lr.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
# TODO-END
print(f"mse={mse:.1f} rmse={rmse:.1f} mae={mae:.1f} r2={r2:.4f}")
assert 0.6 < r2 < 0.9

# %%
plt.scatter(y_test.values.ravel(), y_pred.ravel(), alpha=0.4)
lim = [0, float(max(y_test.values.max(), y_pred.max()))]
plt.plot(lim, lim, "r--")
plt.xlabel("actual rent")
plt.ylabel("predicted rent")
plt.show()

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 계수 `bedrooms` 가 음수인 이유는? (`size_sqft`, `bathrooms` 와의 다중공선성)
# 2. RMSE 와 MAE 가 다른 이유는? 이상치에 더 민감한 것은?
# 3. R² 가 높아도 예측이 믿을 만하지 않은 경우는?
