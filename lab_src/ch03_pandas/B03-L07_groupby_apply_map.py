# %% [markdown]
# # B03-L07 · groupby / apply / map
#
# **목표**: `groupby()` 로 그룹별 통계를 구하고 `apply()`, `map()` 으로 값을 일괄 변환한다.
# **소요시간**: 15분

# %%
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "city": ["Busan", "Busan", "Busan", "Busan", "Seoul", "Seoul", "Seoul"],
    "fruits": ["Apple", "Orange", "Banana", "Banana", "Apple", "Apple", "Banana"],
    "price": [100, 200, 250, 300, 150, 200, 400],
    "quantity": [1, 2, 3, 4, 5, 6, 7],
})
df

# %% [markdown]
# ## Step 1. groupby (Practice 8-1)

# %%
# TODO-START: city 별 price 평균을 city_mean 에 저장
city_mean = df.groupby("city")["price"].mean()
# TODO-END
print(city_mean)
assert city_mean["Busan"] == 212.5 and city_mean["Seoul"] == 250.0

# %% [markdown]
# ## Step 2. 두 컬럼으로 groupby
# 두 컬럼으로 묶으면 MultiIndex 결과가 된다. Pandas 3.x 에서는 문자열 컬럼에 `mean()` 을 쓰면 오류이므로
# 계산할 숫자 컬럼을 명시한다.

# %%
# TODO-START: city, fruits 로 묶어 price, quantity 평균을 two 에 저장
two = df.groupby(["city", "fruits"])[["price", "quantity"]].mean()
# TODO-END
print(two)
assert two.loc[("Busan", "Banana"), "price"] == 275.0

# %%
print(df.groupby("city").agg(total_qty=("quantity", "sum"), max_price=("price", "max")))
print(df.groupby(["city", "fruits"]).mean(numeric_only=True).shape)

# %% [markdown]
# ## Step 3. apply (Practice 8-2)
# `DataFrame.apply(func)` 는 기본적으로 **컬럼 단위(axis=0)** 로 함수를 적용한다.

# %%
d = pd.DataFrame([[4, 9]] * 3, columns=["A", "B"])
# TODO-START: 모든 값에 np.sqrt 를 적용해 sq 에 저장
sq = d.apply(np.sqrt)
# TODO-END
print(sq)
assert sq["A"].tolist() == [2.0] * 3

# %%
# TODO-START: 컬럼별 합계를 apply(np.sum, axis=0) 로 구해 sm 에 저장
sm = d.apply(np.sum, axis=0)
# TODO-END
print(sm)
assert sm["A"] == 12 and sm["B"] == 27

# %% [markdown]
# ## Step 4. map
# `Series.map()` 은 함수 또는 딕셔너리로 값을 변환한다. 여러 컬럼 전체에 요소별로 적용할 때는 `DataFrame.map()`(Pandas 2.1+; 예전 이름 `applymap`) 을 쓴다.

# %%
# TODO-START: city 가 'Seoul' 이면 'SEO', 아니면 'BUS' 인 TAG 컬럼 만들기 (lambda + map)
df["TAG"] = df["city"].map(lambda c: "SEO" if c == "Seoul" else "BUS")
# TODO-END
print(df)
assert df["TAG"].to_list().count("SEO") == 3

# %%
# TODO-START: TAG 값을 딕셔너리 {'BUS':0, 'SEO':1} 로 변환해 같은 컬럼에 대입
df["TAG"] = df["TAG"].map({"BUS": 0, "SEO": 1})
# TODO-END
print(df["TAG"].to_list())
assert df["TAG"].to_list() == [0, 0, 0, 0, 1, 1, 1]

# %%
print(d.map(lambda v: v * 10))    # DataFrame.map: 모든 요소에 적용

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `groupby('city')['price'].mean()` 과 `groupby('city').mean()` 의 결과 차이는?
# 2. `apply` 와 `map` 중 딕셔너리로 값을 치환할 수 있는 것은?
