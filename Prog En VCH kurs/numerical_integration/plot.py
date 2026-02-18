import matplotlib.pyplot as plt
import numpy as np


def plot_rectangles(f, ax, a, b, n, integration_data):
    """Визуализация метода прямоугольников"""
    # Основной график функции
    x_plot = np.linspace(a, b, 400)
    y_plot = [f(x) for x in x_plot]

    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="f(x)")
    ax.grid(True, alpha=0.3)

    # Прямоугольники
    h = (b - a) / n
    colors = plt.cm.magma(np.linspace(0, 1, n))

    for i, data in enumerate(integration_data):
        x_left = a + i * h
        x_right = a + (i + 1) * h
        f_value = data["f_value"]

        # Рисуем прямоугольник
        rect = plt.Rectangle(
            (x_left, 0),
            h,
            f_value,
            alpha=0.5,
            color=colors[i],
            label=f"Прямоугольник {i+1}" if i < 3 else "",
        )
        ax.add_patch(rect)

        # Рисуем вертикальную линию
        ax.plot([x_right, x_right], [0, f_value], "r-", alpha=0.7)

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Метод прямоугольников")
    ax.legend()


def plot_trapezoidal(f, ax, a, b, n, integration_data):
    """Визуализация метода трапеций"""
    # Основной график функции
    x_plot = np.linspace(a, b, 400)
    y_plot = [f(x) for x in x_plot]

    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="f(x)")
    ax.grid(True, alpha=0.3)

    # Трапеции
    h = (b - a) / n
    colors = plt.cm.plasma(np.linspace(0, 1, n))

    for i, data in enumerate(integration_data):
        x_left = data["x_left"]
        x_right = data["x_right"]
        f_left = data["f_left"]
        f_right = data["f_right"]

        # Рисуем трапецию
        vertices = [(x_left, 0), (x_right, 0), (x_right, f_right), (x_left, f_left)]
        polygon = plt.Polygon(
            vertices,
            alpha=0.5,
            color=colors[i],
            label=f"Трапеция {i+1}" if i < 3 else "",
        )
        ax.add_patch(polygon)

        # Рисуем боковые стороны
        ax.plot([x_left, x_left], [0, f_left], "r-", alpha=0.7)
        ax.plot([x_right, x_right], [0, f_right], "r-", alpha=0.7)
        ax.plot([x_left, x_right], [f_left, f_right], "r-", alpha=0.7)

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Метод трапеций")
    ax.legend()


def plot_simpson(f, ax, a, b, n, integration_data):
    """Визуализация метода Симпсона"""
    # Убедимся, что n четное для метода Симпсона
    if n % 2 != 0:
        n = n + 1

    # Основной график функции
    x_plot = np.linspace(a, b, 400)
    y_plot = [f(x) for x in x_plot]

    ax.plot(x_plot, y_plot, "b-", linewidth=2, label="f(x)")
    ax.grid(True, alpha=0.3)

    # Ищем данные о параболах в integration_data
    parabola_data = None
    for data in integration_data:
        if isinstance(data, dict) and "parabolas" in data:
            parabola_data = data["parabolas"]
            break

    print("Найдено парабол:", len(parabola_data) if parabola_data else 0)

    # Если нашли данные о параболах - используем их
    if parabola_data:
        colors = plt.cm.viridis(np.linspace(0, 1, len(parabola_data)))

        for i, parabola in enumerate(parabola_data):
            x0, x2 = parabola["x_range"]
            A, B, C = parabola["A"], parabola["B"], parabola["C"]
            x1 = parabola["x1"]

            print(f"Парабола {i+1}: A={A:.6f}, B={B:.6f}, C={C:.6f}")
            print(f"  Кривизна: {A:.10f}")

            # Рисуем параболу на отрезке
            x_parabola = np.linspace(x0, x2, 50)
            # Парабола: A*(x-x1)^2 + B*(x-x1) + C
            y_parabola = A * (x_parabola - x1) ** 2 + B * (x_parabola - x1) + C

            # Рисуем саму параболу линией
            ax.plot(x_parabola, y_parabola, "r--", linewidth=1.5, alpha=0.8)

            # Заливаем область под параболой
            ax.fill_between(
                x_parabola,
                y_parabola,
                alpha=0.3,
                color=colors[i],
                label=f"Парабола {i+1}" if i < 3 else "",
            )

            # Рисуем точки данных
            ax.plot(
                [x0, x1, x2],
                [parabola["f0"], parabola["f1"], parabola["f2"]],
                "ro",
                markersize=6,
            )

    else:
        print("Данные о параболах не найдены!")

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Метод Симпсона")
    ax.legend()
