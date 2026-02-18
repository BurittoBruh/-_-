import matplotlib.pyplot as plt
import numpy as np
import math


def plot_solution_comparison(methods_data, method_names, exact_solution_func, ax):
    """
    Визуализация решений разными методами и сравнение с точным решением

    Args:
        methods_data: список данных по методам
        method_names: список названий методов
        exact_solution_func: функция точного решения
        ax: оси для построения
    """
    # Очищаем график
    ax.clear()

    # Определяем общий диапазон x
    all_x = []
    for data in methods_data:
        all_x.extend([point["x"] for point in data])

    x_min = min(all_x)
    x_max = max(all_x)

    # Создаем плотную сетку для точного решения
    x_dense = np.linspace(x_min, x_max, 1000)
    y_exact = [exact_solution_func(x) for x in x_dense]

    # Строим точное решение
    ax.plot(x_dense, y_exact, "k-", linewidth=2, label="Точное решение", alpha=0.8)

    # Цвета для разных методов
    colors = ["red", "blue", "green", "orange", "purple"]
    markers = ["o", "s", "^", "D", "v"]

    # Строим численные решения
    for i, (data, name) in enumerate(zip(methods_data, method_names)):
        x_vals = [point["x"] for point in data]
        y_vals = [point["y"] for point in data]

        color = colors[i % len(colors)]
        marker = markers[i % len(markers)]

        ax.plot(
            x_vals,
            y_vals,
            marker=marker,
            color=color,
            linewidth=1.5,
            markersize=4,
            label=name,
            alpha=0.8,
        )

        # Отмечаем начальную точку для первого метода
        if i == 0:
            ax.plot(
                x_vals[0],
                y_vals[0],
                "go",
                markersize=8,
                markeredgecolor="black",
                markeredgewidth=1,
                label="Начальное условие",
            )

    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Решение дифференциального уравнения")
    ax.legend(loc="best")

    # Увеличиваем размер графика
    ax.figure.set_size_inches(10, 6)
    ax.figure.tight_layout()
