# %% [markdown]
# # B06-L04 · 다항 회귀 (Polynomial Regression)
#
# **목표**: 곡선 형태 데이터에 `PolynomialFeatures` + `LinearRegression` 을 적용해 2차식 계수를 복원한다.
#
# **소요시간**: 10분

# %%
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# %% [markdown]
# ## Step 1. 데이터 생성 (Practice 8-2)
#
# 참 모델은 `y = 2x² + x + 10 + 노이즈` 이다. 교재는 시드를 고정하지 않아 결과가 달라지므로 시드를 고정한다.

# %%
rng = np.random.default_rng(42)
X = -5 + 15 * rng.random((100, 1))
noise = 10 * rng.standard_normal((100, 1))
y = 2 * X**2 + 1 * X + 10 + noise
plt.plot(X, y, ".")
plt.xlabel("X")
plt.ylabel("Y", rotation=0)
plt.show()

# %% [markdown]
# ## Step 2. 다항 특성 변환과 학습
#
# `degree=2, include_bias=False` 는 [x, x²] 두 열을 만든다. 모델은 x 에 대해 곡선이지만 **계수에 대해서는 선형**이므로 `LinearRegression` 으로 학습한다.

# %%
# TODO-START: PolynomialFeatures(degree=2, include_bias=False) 로 X 를 변환해 X_poly 를 만들고 LinearRegression 학습
poly_features = PolynomialFeatures(degree=2, include_bias=False)
X_poly = poly_features.fit_transform(X)
lr = LinearRegression()
lr.fit(X_poly, y)
# TODO-END
print(X_poly[:3])
print("intercept:", lr.intercept_, "coef:", lr.coef_)
assert X_poly.shape == (100, 2)
assert abs(lr.coef_[0, 1] - 2) < 0.3

# %% [markdown]
# ## Step 3. 예측 곡선 시각화
#
# 학습에 쓴 변환기는 `fit` 없이 `transform` 만 호출한다.

# %%
# TODO-START: X_new=np.linspace(-5, 10, 100) 를 같은 변환기로 transform(fit 아님) 하여 y_new 예측
X_new = np.linspace(-5, 10, 100).reshape(-1, 1)
y_new = lr.predict(poly_features.transform(X_new))
# TODO-END
plt.plot(X, y, ".")
plt.plot(X_new, y_new, "r", linewidth=2, label="Polynomial Predictions")
plt.legend()
plt.show()
r2 = r2_score(y, lr.predict(X_poly))
print("R2:", round(r2, 4))
assert r2 > 0.95

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. degree 를 너무 크게 하면 어떤 문제(과적합)가 생길까?
# 2. 학습한 변환기를 새 데이터에 쓸 때 `transform` 만 쓰는 이유는?
