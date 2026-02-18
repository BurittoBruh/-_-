import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple, Callable
from .core import (
    lagrange_interpolation,
    newton_interpolation,
    cubic_spline_interpolation,
)


def plot_lagrange(x_points: List[float], y_points: List[float], target_x: float, ax):
    """Визуализация интерполяции Лагранжа"""
    # Вычисляем значение в целевой точке
    target_y = lagrange_interpolation(x_points, y_points, target_x)

    # Создаем точки для гладкого графика
    x_min, x_max = min(x_points) - 1, max(x_points) + 1
    y_min, y_max = min(y_points) - 1, max(y_points) + 1
    x_plot = np.linspace(x_min, x_max, 400)
    y_plot = [lagrange_interpolation(x_points, y_points, x) for x in x_plot]

    # Строим график
    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="Полином Лагранжа")
    ax.scatter(
        x_points, y_points, color="red", s=80, zorder=5, label="Узлы интерполяции"
    )
    ax.scatter(
        [target_x],
        [target_y],
        color="green",
        s=100,
        zorder=6,
        label=f"f({target_x}) = {target_y:.4f}",
    )

    # Настройки графика
    ax.axhline(0, color="black", linewidth=0.5)
    ax.axvline(0, color="black", linewidth=0.5)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Интерполяция методом Лагранжа")
    ax.legend()

    # Добавляем вертикальную линию к целевой точке
    ax.axvline(target_x, color="green", linestyle="--", alpha=0.7)


def plot_newton(x_points: List[float], y_points: List[float], target_x: float, ax):
    """Визуализация интерполяции Ньютона"""
    # Вычисляем значение в целевой точке
    target_y, coefficients = newton_interpolation(x_points, y_points, target_x)

    # Создаем точки для гладкого графика
    x_min, x_max = min(x_points) - 1, max(x_points) + 1
    x_plot = np.linspace(x_min, x_max, 400)
    y_plot = [newton_interpolation(x_points, y_points, x)[0] for x in x_plot]

    # Строим график
    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="Полином Ньютона")
    ax.scatter(
        x_points, y_points, color="red", s=80, zorder=5, label="Узлы интерполяции"
    )
    ax.scatter(
        [target_x],
        [target_y],
        color="green",
        s=100,
        zorder=6,
        label=f"f({target_x}) = {target_y:.4f}",
    )

    # Настройки графика
    ax.axhline(0, color="black", linewidth=0.5)
    ax.axvline(0, color="black", linewidth=0.5)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Интерполяция методом Ньютона")
    ax.legend()

    # Добавляем вертикальную линию к целевой точке
    ax.axvline(target_x, color="green", linestyle="--", alpha=0.7)


def plot_cubic_spline(
    x_points: List[float], y_points: List[float], target_x: float, ax
):
    """Визуализация кубического сплайна"""
    # Вычисляем значение в целевой точке
    target_y, spline_coeffs = cubic_spline_interpolation(x_points, y_points, target_x)

    # Создаем точки для гладкого графика
    x_min, x_max = min(x_points) - 0.5, max(x_points) + 0.5
    x_plot = np.linspace(x_min, x_max, 400)

    # Вычисляем значения сплайна
    y_plot = []
    for x in x_plot:
        y_val, _ = cubic_spline_interpolation(x_points, y_points, x)
        y_plot.append(y_val)

    # Строим график
    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="Кубический сплайн")
    ax.scatter(
        x_points, y_points, color="red", s=80, zorder=5, label="Узлы интерполяции"
    )
    ax.scatter(
        [target_x],
        [target_y],
        color="green",
        s=100,
        zorder=6,
        label=f"f({target_x}) = {target_y:.4f}",
    )

    # Размечаем сегменты сплайна
    for i in range(len(x_points) - 1):
        ax.axvline(x_points[i], color="gray", linestyle=":", alpha=0.5)

    # Настройки графика
    ax.axhline(0, color="black", linewidth=0.5)
    ax.axvline(0, color="black", linewidth=0.5)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Интерполяция кубическим сплайном")
    ax.legend()

    # Добавляем вертикальную линию к целевой точке
    ax.axvline(target_x, color="green", linestyle="--", alpha=0.7)
