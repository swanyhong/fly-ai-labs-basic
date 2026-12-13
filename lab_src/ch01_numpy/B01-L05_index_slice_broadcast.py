# %% [markdown]
# # B01-L05 · 인덱싱·슬라이싱·브로드캐스팅 맛보기
#
# **목표**: 교재 Review 에서 예고한 인덱싱, 슬라이싱, 브로드캐스팅을 직접 실행하고 결과 shape 를 예측한다.
#
# **소요 시간**: 10분

# %%
import numpy as np
from labenv import SMOKE

# %% [markdown]
# ## Step 1. 인덱싱과 음수 인덱스
#
# 1차원 배열은 `a[i]`, 2차원 배열은 `a[행, 열]` 로 원소 하나를 꺼냅니다. 음수 인덱스는 뒤에서부터 셉니다.

# %%
data = np.array([10, 20, 30, 40, 50])
m = np.arange(1, 10).reshape(3, 3)
print(m)
# TODO-START: data 의 마지막 원소 last, m 의 2행 3열(0 기준 [1, 2]) 원소 item 을 구하세요
last = data[-1]
item = m[1, 2]
# TODO-END
print(last, item)
assert last == 50 and item == 6

# %% [markdown]
# ## Step 2. 슬라이싱과 결과 shape
#
# `시작:끝` 은 끝을 포함하지 않습니다. **정수 인덱스는 축을 없애고, 슬라이스는 축을 유지**합니다.

# %%
# TODO-START: data[0:2], data[1:], data[-2:] 결과를 s1, s2, s3 에 저장하세요
s1 = data[0:2]
s2 = data[1:]
s3 = data[-2:]
# TODO-END
print(s1, s2, s3)
assert s1.tolist() == [10, 20] and s3.tolist() == [40, 50]

# %%
exprs = {
    "m[:2, 1:]": m[:2, 1:],
    "m[2]": m[2],
    "m[2, :]": m[2, :],
    "m[2:, :]": m[2:, :],
    "m[1, :2]": m[1, :2],
    "m[1:2, :2]": m[1:2, :2],
    "m[:, :2]": m[:, :2],
}
for k, v in exprs.items():
    print(f"{k:12s} shape={v.shape}")
assert exprs["m[2]"].shape == (3,) and exprs["m[2:, :]"].shape == (1, 3)

# %% [markdown]
# ## Step 3. 브로드캐스팅
#
# shape 가 다른 배열끼리도 연산할 수 있습니다. 길이 1인 축이 상대 shape 에 맞게 늘어난 것처럼 계산됩니다.

# %%
a = np.array([1, 2, 3])
# TODO-START: 스칼라 2 를 곱한 d1, shape (3,1) 열 벡터 [[10],[20],[30]] 와 a 를 더한 d2 를 구하세요
d1 = a * 2
d2 = np.array([[10], [20], [30]]) + a
# TODO-END
print(d1)
print(d2, d2.shape)
assert d1.tolist() == [2, 4, 6] and d2.shape == (3, 3) and d2[2, 2] == 33

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `m[1]`, `m[1:2]` 의 shape 는 왜 다를까요?
# 2. 브로드캐스팅이 안 되는 shape 조합(예: (3,) 와 (4,))을 실행하면 어떤 오류가 나올까요?
