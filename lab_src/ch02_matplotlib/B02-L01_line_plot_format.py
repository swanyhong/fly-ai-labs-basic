# %% [markdown]
# # B02-L01 · 선 그래프와 포맷 문자열
#
# **목표**: `plt.plot()` 으로 선 그래프를 그리고, 제목·축 이름·포맷 문자열(fmt)·선 두께·마커 크기를 지정한다.
#
# **소요시간**: 15분

# %%
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

print(matplotlib.__version__)
plt.style.use("default")

# %% [markdown]
# ## Step 1. 기본 선 그래프 (Practice 2-1)
#
# `plot()` 에 배열을 한 개만 주면 그 배열이 **y 값**이 되고 x 는 0, 1, 2, ... 인덱스가 사용된다.
# x, y 를 모두 주면 두 배열이 짝을 이룬다.

# %%
x = np.arange(0, 10) ** 2
plt.plot(x)
plt.show()
plt.close("all")

# %%
# TODO-START: x = np.arange(10, 20, 0.1), y = x**2 를 만들고 plt.plot(x, y) 로 그리기
x = np.arange(10, 20, 0.1)
y = x**2
plt.plot(x, y)
# TODO-END
assert len(plt.gca().lines) == 1
assert len(plt.gca().lines[0].get_xdata()) == 100
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 2. 제목과 축 이름 (Practice 2-2)

# %%
x = np.arange(0, 10)
y = x**2
plt.plot(x, y)
# TODO-START: plt.title('This is title'), plt.xlabel('X-axis'), plt.ylabel('Y-axis') 호출
plt.title("This is title")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
# TODO-END
ax = plt.gca()
assert ax.get_title() == "This is title"
assert ax.get_xlabel() == "X-axis" and ax.get_ylabel() == "Y-axis"
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 3. 한 그림에 여러 선 (Practice 2-3)
#
# `plot()` 을 여러 번 호출하면 같은 Axes 에 선이 겹쳐 그려지고, 색상은 자동으로 순환 배정된다.

# %%
x = np.linspace(0, 10, 100)
y = np.sin(x)
z = np.cos(x)
# TODO-START: sin(y) 와 cos(z) 곡선을 각각 plot() 으로 그리기
plt.plot(x, y)
plt.plot(x, z)
# TODO-END
assert len(plt.gca().lines) == 2
colors = {ln.get_color() for ln in plt.gca().lines}
print("자동 배정된 색상:", colors)
assert len(colors) == 2
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 4. 포맷 문자열 `'[color][marker][line]'` (Practice 3-1, 3-2)
#
# | 색 | 선 | 마커 |
# |---|---|---|
# | `b g r k` | `-` `--` `-.` `:` | `.` `o` `^` `v` `*` |

# %%
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.sin(x + 0.5)
y3 = np.sin(x + 1)
plt.plot(x, y1, "r--")
plt.plot(x, y2, "b.")
plt.plot(x, y3, "g-.")
plt.show()
plt.close("all")

# %%
x = np.arange(10)
# TODO-START: 'r.--', 'bo-', 'gv-.' 포맷 문자열로 x, x+2, x+4 세 선 그리기
plt.plot(x, x, "r.--")
plt.plot(x, x + 2, "bo-")
plt.plot(x, x + 4, "gv-.")
# TODO-END
lines = plt.gca().lines
assert [ln.get_marker() for ln in lines] == [".", "o", "v"]
assert [ln.get_linestyle() for ln in lines] == ["--", "-", "-."]
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 5. 선 두께와 마커 크기 (Practice 3-3)
#
# 포맷 문자열로 표현할 수 없는 값은 키워드 인자 `linewidth`(`lw`), `markersize`(`ms`) 로 지정한다.

# %%
x = np.arange(10)
# TODO-START: 첫 선은 markersize=20, 둘째 선은 linewidth=3, 셋째 선은 linewidth=3 과 markersize=10
plt.plot(x, x, "r.--", markersize=20)
plt.plot(x, x + 2, "bo-", linewidth=3)
plt.plot(x, x + 4, "gv-.", linewidth=3, markersize=10)
# TODO-END
l0, l1, l2 = plt.gca().lines
assert l0.get_markersize() == 20 and l1.get_linewidth() == 3
assert l2.get_linewidth() == 3 and l2.get_markersize() == 10
plt.show()
plt.close("all")

# %% [markdown]
# ## 정리 / 생각해 보기
#
# 1. `plt.plot(x)` 와 `plt.plot(x, y)` 의 차이는 무엇인가?
# 2. `'bo-'` 와 `'b-o'` 처럼 포맷 문자열 순서를 바꾸면 어떻게 될까? 직접 실행해 보자.
# 3. 같은 선 스타일을 `linestyle='--'`, `color='r'` 키워드로 쓰는 것과 `'r--'` 의 장단점은?
