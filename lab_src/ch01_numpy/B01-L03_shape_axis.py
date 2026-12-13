# %% [markdown]
# # B01-L03 · 배열의 형태(shape)와 축(axis)
#
# **목표**: `(5,)`, `(1, 5)`, `(5, 1)` 의 차이를 이해하고, `axis` 를 지정한 합계 연산을 수행한다.
#
# **소요 시간**: 10분

# %%
import numpy as np
from labenv import SMOKE

# %% [markdown]
# ## Step 1. 3차원 배열의 shape 와 축
#
# `shape` 튜플의 순서가 `axis 0, 1, 2` 의 순서입니다.

# %%
arr = np.array([[[1, 2, 3, 4], [5, 6, 7, 8]],
                [[9, 10, 11, 12], [13, 14, 15, 16]],
                [[17, 18, 19, 20], [21, 22, 23, 24]]])
print('shape :', arr.shape)
# TODO-START: 각 축(axis 0,1,2)의 원소 개수를 shape 에서 꺼내 변수에 저장하세요
n0, n1, n2 = arr.shape
# TODO-END
print(n0, n1, n2)
assert (n0, n1, n2) == (3, 2, 4)

# %% [markdown]
# ## Step 2. 원소 개수가 1인 축
#
# 같은 5개 숫자라도 리스트의 중첩 모양에 따라 shape 가 달라집니다.

# %%
x = np.array([1, 2, 3, 4, 5])
# TODO-START: 같은 숫자로 행 벡터 y(1, 5) 와 열 벡터 z(5, 1) 을 리스트 중첩으로 만드세요
y = np.array([[1, 2, 3, 4, 5]])
z = np.array([[1], [2], [3], [4], [5]])
# TODO-END
print(x.shape, y.shape, z.shape)
assert x.shape == (5,) and y.shape == (1, 5) and z.shape == (5, 1)

# %% [markdown]
# ## Step 3. axis 를 지정한 합계
#
# 축을 지정하지 않으면 전체 원소를 대상으로 하고, `axis=0` 은 행 방향(세로로 합), `axis=1` 은 열 방향(가로로 합)입니다.
# 결과에서는 합산한 축이 사라집니다.

# %%
m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# TODO-START: 전체 합 total, 열별 합 col_sum(axis=0), 행별 합 row_sum(axis=1) 을 구하세요
total = np.sum(m)
col_sum = np.sum(m, axis=0)
row_sum = np.sum(m, axis=1)
# TODO-END
print(total)
print(col_sum)
print(row_sum)
assert total == 45
assert col_sum.tolist() == [12, 15, 18] and row_sum.tolist() == [6, 15, 24]

# %% [markdown]
# ## Step 4. 3차원 배열에서 axis 연산
#
# `arr` (3, 2, 4) 에서 `axis=0` 으로 합하면 어떤 shape 가 될지 **먼저 예측**한 뒤 확인합니다.

# %%
# TODO-START: arr 의 axis=0, 1, 2 합계를 각각 s0, s1, s2 에 저장하세요
s0 = arr.sum(axis=0)
s1 = arr.sum(axis=1)
s2 = arr.sum(axis=2)
# TODO-END
print(s0.shape, s1.shape, s2.shape)
assert s0.shape == (2, 4) and s1.shape == (3, 4) and s2.shape == (3, 2)

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `(5,)` 와 `(1, 5)` 는 출력할 때 무엇이 다른가요? 딥러닝 입력에서 왜 중요할까요?
# 2. `axis=1` 합계 결과가 왜 행 개수와 같은 길이일까요?
