import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple, Callable
from .core import (
    newton_polynomial_derivative,
)


def plot_newton_polynomial_derivative(
    x_points: List[float],
    y_points: List[float],
    target_x: float,
    order: int,
    derivative_func: Callable,
    ax,
):
    """Визуализация дифференцирования через полином Ньютона"""

    # Вычисляем значение производной
    derivative, _, poly_func = newton_polynomial_derivative(
        x_points, y_points, target_x, order
    )

    # Создаем точки для гладкого графика
    x_min, x_max = min(x_points) - 1, max(x_points) + 1
    x_plot = np.linspace(x_min, x_max, 400)
    y_plot = [poly_func(x) for x in x_plot]

    # Вычисляем касательную (для первой производной)
    if order == 1:
        y_target = poly_func(target_x)
        tangent_slope = derivative
        tangent_x = np.linspace(target_x - 1, target_x + 1, 50)
        tangent_y = y_target + tangent_slope * (tangent_x - target_x)

    # Определяем хорошие границы по Y
    y_values = y_points + [poly_func(x) for x in [x_min, x_max, target_x]]
    if order == 1:
        y_values += list(tangent_y)

    y_min, y_max = min(y_values), max(y_values)
    y_range = y_max - y_min

    # Добавляем отступы (20% от диапазона)
    y_padding = y_range * 0.2
    y_min_display = y_min - y_padding
    y_max_display = y_max + y_padding

    # Если диапазон слишком маленький (например, все значения близки к 0)
    if y_range < 1e-10:
        y_min_display = -1
        y_max_display = 1

    # Строим график
    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="Полином Ньютона")
    ax.scatter(
        x_points, y_points, color="red", s=80, zorder=5, label="Узлы интерполяции"
    )
    ax.scatter(
        [target_x],
        [poly_func(target_x)],
        color="green",
        s=100,
        zorder=6,
        label=f"f({target_x}) = {poly_func(target_x):.4f}",
    )

    if order == 1:
        ax.plot(
            tangent_x,
            tangent_y,
            "g--",
            linewidth=2,
            label=f"Касательная: f'({target_x}) = {derivative:.4f}",
        )

    # Настройки графика
    ax.axhline(0, color="black", linewidth=0.5)
    ax.axvline(0, color="black", linewidth=0.5)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Дифференцирование через полином Ньютона")
    ax.legend()

    # Добавляем вертикальную линию к целевой точке
    ax.axvline(target_x, color="green", linestyle="--", alpha=0.7)

    # Устанавливаем правильные границы
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min_display, y_max_display)

    # Увеличиваем размер графика
    ax.figure.set_size_inches(8, 6)
    ax.figure.tight_layout()
