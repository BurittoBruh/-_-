import math
from typing import Callable, Tuple, List


def numeric_derivative(f: Callable[[float], float], x: float, h=1e-6) -> float:
    return (f(x + h) - f(x - h)) / (2 * h)


def safe_float(s: str, default=0.0) -> float:
    try:
        return float(s.replace(",", "."))
    except:
        return default


def sign(x):
    return math.copysign(1, x)
