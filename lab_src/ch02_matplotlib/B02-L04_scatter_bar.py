# %% [markdown]
# # B02-L04 · 산점도와 막대 그래프
#
# **목표**: 연속형 두 변수의 관계는 `scatter()`, 범주형 값의 비교는 `bar()`/`barh()` 로 그리고 크기·색상·방향을 조절한다.
#
# **소요시간**: 15분

# %%
import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")
np.random.seed(42)

# %% [markdown]
# ## Step 1. 기본 산점도 (Practice 7-1)

# %%
# TODO-START: 0~1 균등 난수 30개씩 x, y 를 만들고 plt.scatter(x, y) 로 그리기
x = np.random.rand(30)
y = np.random.rand(30)
plt.scatter(x, y)
# TODO-END
assert len(plt.gca().collections) == 1
assert plt.gca().collections[0].get_offsets().shape == (30, 2)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 2. 점의 크기·색상·투명도 (Practice 7-2)
#
# - `s`: 점의 **면적**(point²). `plot(markersize=20)` 과 같은 크기를 `scatter` 에서 얻으려면 `s=20**2`.
# - `c`: 색상(숫자 배열이면 컬러맵으로 변환), `alpha`: 투명도(0~1)

# %%
n = 50
x = np.random.rand(n)
y = np.random.rand(n)
# TODO-START: area = (30 * 난수)**2, colors = 난수 로 만들고 scatter(x, y, s=area, c=colors, alpha=0.7)
area = (30 * np.random.rand(n)) ** 2
colors = np.random.rand(n)
plt.scatter(x, y, s=area, c=colors, alpha=0.7)
# TODO-END
sc = plt.gca().collections[0]
assert len(sc.get_sizes()) == n
assert sc.get_alpha() == 0.7
plt.colorbar(sc, label="color value")
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 3. 기본 막대 그래프 (Practice 8-1)
#
# 막대 그래프는 **범주형** 데이터(문자열 x)를 다룬다.

# %%
x = ["A", "B", "C", "D"]
y = [5.0, 25.0, 50.0, 20.0]
# TODO-START: plt.bar(x, y) 로 막대 그래프 그리기
plt.bar(x, y)
# TODO-END
assert len(plt.gca().patches) == 4
assert [p.get_height() for p in plt.gca().patches] == y
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 4. 막대 색상 변경 (Practice 8-2)
#
# `color` 에 한 가지 색을 주면 전체가, 색상 리스트를 주면 막대별로 적용된다.

# %%
name = ["A", "B", "C", "D"]
y = [5.0, 25.0, 50.0, 20.0]
z = [8.0, 20.0, 25.0, 6.0]
fig, ax = plt.subplots(1, 2)
fig.set_size_inches(12, 5)
# TODO-START: ax[0] 에 y 를 color='#33aaff' 로, ax[1] 에 z 를 color=['r','g','b','k'] 로 bar() 그리기
ax[0].bar(name, y, color="#33aaff")
ax[1].bar(name, z, color=["r", "g", "b", "k"])
# TODO-END
assert len(ax[0].patches) == 4 and len(ax[1].patches) == 4
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 5. 가로 막대 그래프 (Practice 8-3)
#
# `barh()` 는 범주가 y 축, 값이 x 축(가로 길이)이다. 범주가 길 때 읽기 좋다.

# %%
# TODO-START: plt.barh(name, y) 로 가로 막대 그래프 그리기
plt.barh(name, y)
# TODO-END
assert plt.gca().patches[2].get_width() == 50.0
plt.show()
plt.close("all")

# %% [markdown]
# ## 정리 / 생각해 보기
#
# 1. `scatter(s=...)` 에 `markersize` 와 같은 크기를 주려면 값을 어떻게 변환하는가?
# 2. 값이 서로 다른 단위의 두 변수는 막대 그래프와 산점도 중 어느 쪽으로 비교하는 것이 적절한가?
# 3. `bar()` 와 `barh()` 에서 x, y 에 해당하는 인자는 어떻게 달라지는가?
