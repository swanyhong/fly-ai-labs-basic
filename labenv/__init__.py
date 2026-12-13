"""실습 공통 도우미 (Codespaces/로컬/CI 공용).

- DATA_DIR : 저장소의 datasets/ 절대 경로
- SMOKE    : 환경변수 LAB_SMOKE=1 이면 CI/강사 점검용 '빠른 실행 모드' (정확도 확인이 아닌 코드 동작 확인)
- epochs() : SMOKE 에서는 1 epoch 로 축소
- load_mnist() 등 : 정상 모드에서는 Keras 가 데이터를 내려받고, SMOKE 에서는 같은 shape 의 난수 데이터를 반환
"""
import os
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "datasets"
SMOKE = os.getenv("LAB_SMOKE", "0") == "1"


def data_path(*parts):
    return str(DATA_DIR.joinpath(*parts))


def epochs(n):
    return 1 if SMOKE else n


def subset(*arrays, n=512):
    """SMOKE 모드에서만 앞쪽 n개 샘플로 축소한다."""
    if not SMOKE:
        return arrays if len(arrays) > 1 else arrays[0]
    out = tuple(a[:n] for a in arrays)
    return out if len(out) > 1 else out[0]


def _fake_image_data(shape, n_classes, n_train=256, n_test=64, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.integers(0, 256, (n_train + n_test, *shape), dtype=np.uint8)
    y = rng.integers(0, n_classes, n_train + n_test)
    return (X[:n_train], y[:n_train]), (X[n_train:], y[n_train:])


def load_mnist():
    if SMOKE:
        return _fake_image_data((28, 28), 10)
    from tensorflow.keras.datasets import mnist
    return mnist.load_data()


def load_fashion_mnist():
    if SMOKE:
        return _fake_image_data((28, 28), 10, seed=1)
    from tensorflow.keras.datasets import fashion_mnist
    return fashion_mnist.load_data()


def load_cifar10():
    """Keras 원본과 동일하게 y 의 shape 는 (N, 1)."""
    if SMOKE:
        (a, b), (c, d) = _fake_image_data((32, 32, 3), 10, seed=2)
        return (a, b.reshape(-1, 1)), (c, d.reshape(-1, 1))
    from tensorflow.keras.datasets import cifar10
    return cifar10.load_data()


def load_imdb(num_words=10000, maxlen=None):
    """(X_train, y_train), (X_test, y_test) - X 는 정수 시퀀스(list) 배열."""
    if SMOKE:
        rng = np.random.default_rng(3)
        mk = lambda n: np.array([list(rng.integers(1, num_words, rng.integers(20, 120))) for _ in range(n)], dtype=object)
        return (mk(256), rng.integers(0, 2, 256)), (mk(64), rng.integers(0, 2, 64))
    from tensorflow.keras.datasets import imdb
    return imdb.load_data(num_words=num_words)
