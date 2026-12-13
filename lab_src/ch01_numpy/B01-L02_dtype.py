# %% [markdown]
# # B01-L02 · 배열의 자료형(dtype) 지정과 변환
#
# **목표**: 배열 생성 시 `dtype` 을 지정하고, `astype()` 으로 변환하며, 변환 시 값이 어떻게 바뀌는지 확인한다.
#
# **소요 시간**: 10분

# %%
import numpy as np
from labenv import SMOKE

# %% [markdown]
# ## Step 1. dtype 추론과 명시적 지정
#
# 정수 리스트, 실수 리스트, 정수·실수 혼합 리스트를 각각
# (추론 / `np.int32` / `np.float32` 지정) 세 방식으로 만들고 `dtype` 을 비교합니다.
# 지정한 `dtype` 이 데이터의 원래 타입보다 우선합니다.

# %%
# TODO-START: 정수 리스트 [1,2,3,4] 로 x(추론), y(np.int64), z(np.float32) 배열을 만드세요
x = np.array([1, 2, 3, 4])
y = np.array([1, 2, 3, 4], dtype=np.int64)
z = np.array([1, 2, 3, 4], dtype=np.float32)
# TODO-END
print(x.dtype, y.dtype, z.dtype)

# %%
# TODO-START: 실수 리스트 [1.0,2.0,3.0,4.0] 로 xf(추론), yf(np.int32), zf(np.float32) 배열을 만드세요
xf = np.array([1.0, 2.0, 3.0, 4.0])
yf = np.array([1.0, 2.0, 3.0, 4.0], dtype=np.int32)
zf = np.array([1.0, 2.0, 3.0, 4.0], dtype=np.float32)
# TODO-END
print(xf.dtype, yf.dtype, zf.dtype)

# %%
xm = np.array([1.1, .2, 17, 41])
ym = np.array([1.1, .2, 17, 41], dtype=np.int32)
zm = np.array([1.1, .2, 17, 41], dtype=np.float32)
print(xm.dtype, ym.dtype, zm.dtype)
print("혼합 리스트 -> 정수 지정:", ym)

# %%
assert yf.dtype == np.int32 and zf.dtype == np.float32
assert xf.dtype == np.float64 and xm.dtype == np.float64
assert z.dtype == np.float32 and y.dtype == np.int64
print("Step 1 OK")

# %% [markdown]
# ## Step 2. 문자열 코드로 dtype 지정
#
# `'i4'`(int32), `'i8'`(int64), `'f4'`(float32), `'f8'`(float64) 문자열로도 지정할 수 있습니다.

# %%
# TODO-START: dtype 문자열 'i4', 'f8' 로 각각 [1, 2, 3] 배열 a, b 를 만드세요
a = np.array([1, 2, 3], dtype='i4')
b = np.array([1, 2, 3], dtype='f8')
# TODO-END
print(a.dtype, b.dtype)
assert a.dtype == np.int32 and b.dtype == np.float64

# %% [markdown]
# ## Step 3. astype() 으로 자료형 변환
#
# `astype()` 은 **새 배열을 반환**하며 원본은 바뀌지 않습니다.
# 실수를 정수로 바꾸면 소수점 이하가 버려집니다(0 방향으로 절단).

# %%
x = np.array([1, 2, 3, 4])
print('before : ', x.dtype)
# TODO-START: x 를 float64 로 변환해 y 에 저장하세요
y = x.astype(np.float64)
# TODO-END
print('after : ', y.dtype)
print('원본 x :', x.dtype)

# %%
f = np.array([1.9, -1.9, 2.5])
# TODO-START: f 를 np.int32 로 변환해 g 에 저장하세요
g = f.astype(np.int32)
# TODO-END
print(f, '->', g)
assert y.dtype == np.float64 and x.dtype != np.float64
assert g.tolist() == [1, -1, 2]

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 정수 배열의 기본 dtype 은 항상 `int32` 일까요? (이 환경의 결과와 교재 결과를 비교해 보세요)
# 2. 실수 배열을 `astype(int)` 하면 반올림일까요, 절단일까요?
