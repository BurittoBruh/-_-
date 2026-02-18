import matplotlib.pyplot as plt
import numpy as np


def plot_simple_iteration_system(f1, f2, ax, x0, y0, x_root, y_root, iteration_data):
    """Визуализация метода простых итераций для систем"""
    # Создаем сетку для построения линий уровня
    x_min, x_max = x0 - 2, x0 + 2
    y_min, y_max = y0 - 2, y0 + 2
    x_max += abs(x_min - x_max) * 1.7
    x_min -= abs(x_min - x_max) * 0.7
    y_max += abs(y_min - y_max) * 0.3
    y_min -= abs(y_min - y_max) * 0.2

    x = np.linspace(x_min, x_max, 100)
    y = np.linspace(y_min, y_max, 100)

    X, Y = np.meshgrid(x, y)

    # Вычисляем значения функций
    Z1 = np.zeros_like(X)
    Z2 = np.zeros_like(X)

    for i in range(X.shape[0]):
        for j in range(X.shape[1]):
            Z1[i, j] = f1(X[i, j], Y[i, j])
            Z2[i, j] = f2(X[i, j], Y[i, j])

    # Строим линии уровня f1=0 и f2=0
    contour1 = ax.contour(
        X, Y, Z1, levels=[0], colors="red", linewidths=2, linestyles="-"
    )
    contour2 = ax.contour(
        X, Y, Z2, levels=[0], colors="blue", linewidths=2, linestyles="-"
    )

    # Отмечаем начальное приближение
    ax.plot(x0, y0, "go", markersize=8, markeredgecolor="black", markeredgewidth=1)

    # Строим траекторию итерацийф
    if len(iteration_data) > 0:
        x_vals = [data["x"] for data in iteration_data]
        y_vals = [data["y"] for data in iteration_data]
        ax.plot(
            x_vals, y_vals, "o-", color="purple", markersize=4, linewidth=1, alpha=0.7
        )

    # Отмечаем корень
    ax.plot(
        x_root, y_root, "ro", markersize=10, markeredgecolor="black", markeredgewidth=1
    )

    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Метод простых итераций для систем")

    # Добавляем легенду с компактными подписями
    from matplotlib.lines import Line2D

    legend_elements = [
        Line2D([0], [0], color="red", lw=2, label="f1=0"),
        Line2D([0], [0], color="blue", lw=2, label="f2=0"),
        Line2D([0], [0], marker="o", color="green", markersize=6, label="Нач. точка"),
        Line2D([0], [0], marker="o", color="purple", markersize=4, label="Итерации"),
        Line2D([0], [0], marker="o", color="red", markersize=8, label="Корень"),
    ]

    ax.legend(handles=legend_elements, loc="upper right", fontsize="small")
    ax.set_aspect("equal")

    # Увеличиваем размер графика
    ax.figure.set_size_inches(8, 6)
    ax.figure.tight_layout()


def plot_newton_system(f1, f2, ax, x0, y0, x_root, y_root, iteration_data):
    """Визуализация метода Ньютона для систем"""
    # Создаем сетку для построения линий уровня
    x_min, x_max = max(0.1, x0 - 1), x0 + 1
    y_min, y_max = max(0.1, y0 - 1), y0 + 1
    x_max += abs(x_min - x_max) * 1.7
    x_min -= abs(x_min - x_max) * 0.7
    y_max += abs(y_min - y_max) * 0.3
    y_min -= abs(y_min - y_max) * 0.2

    x = np.linspace(x_min, x_max, 100)
    y = np.linspace(y_min, y_max, 100)
    X, Y = np.meshgrid(x, y)

    # Вычисляем значения функций
    Z1 = np.zeros_like(X)
    Z2 = np.zeros_like(X)

    for i in range(X.shape[0]):
        for j in range(X.shape[1]):
            Z1[i, j] = f1(X[i, j], Y[i, j])
            Z2[i, j] = f2(X[i, j], Y[i, j])

    # Строим линии уровня f1=0 и f2=0
    contour1 = ax.contour(
        X, Y, Z1, levels=[0], colors="red", linewidths=2, linestyles="-"
    )
    contour2 = ax.contour(
        X, Y, Z2, levels=[0], colors="blue", linewidths=2, linestyles="-"
    )

    # Отмечаем начальное приближение
    ax.plot(x0, y0, "go", markersize=8, markeredgecolor="black", markeredgewidth=1)

    # Строим траекторию итераций Ньютона
    if len(iteration_data) > 0:
        x_vals = [data["x"] for data in iteration_data]
        y_vals = [data["y"] for data in iteration_data]
        ax.plot(
            x_vals, y_vals, "o-", color="orange", markersize=4, linewidth=1.5, alpha=0.8
        )

        # Для первых нескольких итераций показываем направления шагов
        for i, data in enumerate(iteration_data[:3]):
            dx, dy = data["dx"], data["dy"]
            ax.arrow(
                data["x"],
                data["y"],
                dx,
                dy,
                head_width=0.03,
                head_length=0.05,
                fc="orange",
                ec="orange",
                alpha=0.6,
            )

    # Отмечаем корень
    ax.plot(
        x_root, y_root, "ro", markersize=10, markeredgecolor="black", markeredgewidth=1
    )

    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Метод Ньютона для систем")

    # Добавляем легенду с компактными подписями
    from matplotlib.lines import Line2D

    legend_elements = [
        Line2D([0], [0], color="red", lw=2, label="f1=0"),
        Line2D([0], [0], color="blue", lw=2, label="f2=0"),
        Line2D([0], [0], marker="o", color="green", markersize=6, label="Нач. точка"),
        Line2D([0], [0], marker="o", color="orange", markersize=4, label="Итерации"),
        Line2D([0], [0], marker="o", color="red", markersize=8, label="Корень"),
    ]

    ax.legend(handles=legend_elements, loc="upper right", fontsize="small")
    ax.set_aspect("equal")

    # Увеличиваем размер графика
    ax.figure.set_size_inches(8, 6)
    ax.figure.tight_layout()
