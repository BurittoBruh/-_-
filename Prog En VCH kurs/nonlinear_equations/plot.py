import matplotlib.pyplot as plt
import numpy as np


def plot_bisection(f, ax, a_initial, b_initial, root, iteration_data):
    """Визуализация метода бисекции"""
    margin = 0.5
    x_min = min(a_initial, root) - margin
    x_max = max(b_initial, root) + margin

    xs = np.linspace(x_min, x_max, 400)
    ys = [f(x) for x in xs]

    ax.plot(xs, ys, "b-", linewidth=2, label="f(x)")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.grid(True, alpha=0.3)

    colors = plt.cm.viridis(np.linspace(0, 1, len(iteration_data)))

    for i, data in enumerate(iteration_data):
        a, b = data["a"], data["b"]
        c = data["c"]
        fc = data["fc"]

        ax.axvspan(a, b, alpha=0.2, color=colors[i])

        ax.plot(c, fc, "o", color=colors[i], markersize=5, alpha=0.8)

        if i < 5:
            ax.annotate(
                f"{i+1}", (c, fc), xytext=(5, 5), textcoords="offset points", fontsize=8
            )

    ax.plot(a_initial, f(a_initial), "gs", markersize=6, label="Начало a")
    ax.plot(b_initial, f(b_initial), "bs", markersize=6, label="Начало b")

    ax.plot(root, f(root), "ro", markersize=8, label=f"Корень ({root:.6f})")

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Метод половинного деления")
    ax.legend()


def plot_newton(f, ax, x0, root, iteration_data):
    """Визуализация метода Ньютона"""
    x_min = min(x0, root) - 1
    x_max = max(x0, root) + 1

    xs = np.linspace(x_min, x_max, 400)
    ys = [f(x) for x in xs]

    ax.plot(xs, ys, "b-", linewidth=2, label="f(x)")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.grid(True, alpha=0.3)

    colors = plt.cm.plasma(np.linspace(0, 1, min(5, len(iteration_data))))

    for i, data in enumerate(iteration_data[:5]):
        x, fx, dfx = data["x"], data["fx"], data["dfx"]
        tangent_x = np.linspace(x - 0.5, x + 0.5, 50)
        tangent_y = fx + dfx * (tangent_x - x)
        ax.plot(tangent_x, tangent_y, "--", color=colors[i], linewidth=1.5, alpha=0.7)
        ax.plot(x, fx, "o", color=colors[i], markersize=6)

    ax.plot(root, f(root), "ro", markersize=10, label=f"Корень ({root:.6f})")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Метод Ньютона")
    ax.legend()


def plot_secant(f, ax, x0_initial, x1_initial, root, iteration_data):
    """Визуализация метода хорд"""
    x_min = min(x0_initial, x1_initial, root) - 0.5
    x_max = max(x0_initial, x1_initial, root) + 0.5

    xs = np.linspace(x_min, x_max, 400)
    ys = [f(x) for x in xs]

    ax.plot(xs, ys, "b-", linewidth=2, label="f(x)")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.grid(True, alpha=0.3)

    colors = plt.cm.viridis(np.linspace(0, 1, min(5, len(iteration_data))))

    for i, data in enumerate(iteration_data[:5]):
        x0, x1 = data["x0"], data["x1"]
        f0, f1 = data["f0"], data["f1"]

        # Построение хорды
        chord_x = np.linspace(x0, x1, 50)
        chord_y = f0 + (f1 - f0) * (chord_x - x0) / (x1 - x0)

        ax.plot(
            chord_x,
            chord_y,
            "--",
            color=colors[i],
            linewidth=1.5,
            alpha=0.7,
            label=f"Хорда {i+1}" if i < 3 else "",
        )

        ax.plot([x0, x1], [f0, f1], "o", color=colors[i], markersize=6)

        if i < len(iteration_data) - 1:
            next_x = iteration_data[i + 1]["x0"]
            ax.plot([next_x], [0], "s", color=colors[i], markersize=5)

    ax.plot(root, f(root), "ro", markersize=10, label=f"Корень ({root:.6f})")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Метод хорд")
    ax.legend()
