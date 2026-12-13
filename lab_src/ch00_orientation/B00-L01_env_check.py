# %% [markdown]
# # B00-L01 · Codespaces 실습 환경 점검
#
# **목표**: Codespaces 에서 노트북 커널을 선택하고, 이번 과정에서 쓰는 라이브러리가 정상 동작하는지 확인한다.
# **소요 시간**: 15분

# %%
import platform
import sys

# %% [markdown]
# ## Step 1. 파이썬과 커널 확인
# 현재 노트북이 Python 3.10 이상에서 실행되는지 확인합니다.

# %%
print(sys.version)
print(platform.platform())
# TODO-START: 파이썬 버전이 (3, 10) 이상인지 assert 로 검사하세요 (sys.version_info 사용)
assert sys.version_info >= (3, 10)
# TODO-END
print("Python OK")

# %% [markdown]
# ## Step 2. 라이브러리 버전 확인
# 과정에서 사용할 5개 라이브러리를 import 하고 버전을 출력합니다.

# %%
import matplotlib
import numpy as np
import pandas as pd
import seaborn as sns
import sklearn

versions = {
    # TODO-START: 각 라이브러리의 __version__ 을 딕셔너리로 채우세요 (예: "numpy": np.__version__)
    "numpy": np.__version__,
    "pandas": pd.__version__,
    "matplotlib": matplotlib.__version__,
    "seaborn": sns.__version__,
    "scikit-learn": sklearn.__version__,
    # TODO-END
}
for k, v in versions.items():
    print(f"{k:14s} {v}")
assert len(versions) == 5

# %% [markdown]
# ## Step 3. 미니 분석 실행
# NumPy 배열을 만들고 Pandas 로 요약한 뒤 Matplotlib 으로 그래프를 그립니다.

# %%
rng = np.random.default_rng(42)
# TODO-START: 평균 50, 표준편차 10 인 정규분포 난수 100개를 만들어 pandas Series 'scores' 로 저장하세요
scores = pd.Series(rng.normal(50, 10, 100), name="score")
# TODO-END
print(scores.describe().round(2))
assert len(scores) == 100

# %%
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(5, 3))
scores.hist(ax=ax, bins=10)
ax.set_title("Env check: histogram")
plt.show()

# %% [markdown]
# ## Step 4. 데이터 파일 경로 확인
# 이후 실습은 `labenv.data_path()` 로 `datasets/` 폴더를 읽습니다.

# %%
from pathlib import Path

from labenv import DATA_DIR, data_path

print("DATA_DIR =", DATA_DIR)
# TODO-START: data_path 로 'datasets' 폴더 안의 'README_env.txt' 경로를 만들어 readme_path 에 저장하세요
readme_path = data_path("README_env.txt")
# TODO-END
print(Path(readme_path).read_text(encoding="utf-8").strip())

# %% [markdown]
# ## Step 5. 변경 사항 커밋 & 푸시
# 터미널에서 아래 명령을 실행해 내 저장소에 실습 결과를 저장합니다.
# ```bash
# git add -A && git commit -m "B00-L01 환경 점검 완료" && git push
# ```
#
# ### 정리 / 생각해 보기
# 1. Codespace 를 중지(Stop)하면 파일은 어떻게 되는가? (힌트: 삭제와 중지의 차이)
# 2. 라이브러리 버전을 고정(`requirements.txt`)하는 이유는 무엇인가?
