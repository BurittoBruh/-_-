import math
import numpy as np


def euler_method(f, a, y0, b, h, write_callback, verbose=True):
    """
    Решение ОДУ методом Эйлера

    Args:
        f: функция правой части dy/dx = f(x, y)
        a, b: начало и конец отрезка
        y0: начальное условие
        h: шаг
        write_callback: функция для вывода текста
        verbose: подробный вывод

    Returns:
        (x_final, y_final), iteration_data
    """
    iteration_data = []
    x, y = a, y0
    n_steps = int((b - a) / h) + 1

    if verbose:
        write_callback(f"Количество шагов: {n_steps}")
        write_callback("")
        write_callback("Вычислительный процесс:")
        write_callback("Шаг       x          y          f(x,y)      y_новое")
        write_callback("─" * 55)

    iteration_data.append({"x": x, "y": y, "step": 0})

    for step in range(1, n_steps + 1):
        # Вычисляем правую часть
        f_val = f(x, y)

        # Вычисляем следующее значение по методу Эйлера
        y_next = y + h * f_val

        # Сохраняем данные итерации
        iteration_data.append({"x": x + h, "y": y_next, "step": step})

        if verbose:
            write_callback(
                f"{step:<4} {x:>10.4f} {y:>10.6f} {f_val:>10.6f} {y_next:>12.6f}"
            )

        # Обновляем значения для следующего шага
        x += h
        y = y_next

        # Проверяем выход за границы
        if x > b + 1e-10:
            break

    x_final = min(x, b)

    if verbose:
        write_callback("")
        write_callback(f"Решение получено в точке x = {x_final:.4f}")

    return (x_final, y), iteration_data


def runge_kutta_method(f, a, y0, b, h, write_callback, verbose=True):
    """
    Решение ОДУ методом Рунге-Кутта 4-го порядка

    Args:
        f: функция правой части dy/dx = f(x, y)
        a, b: начало и конец отрезка
        y0: начальное условие
        h: шаг
        write_callback: функция для вывода текста
        verbose: подробный вывод

    Returns:
        (x_final, y_final), iteration_data
    """
    iteration_data = []
    x, y = a, y0
    n_steps = int((b - a) / h) + 1

    if verbose:
        write_callback(f"Количество шагов: {n_steps}")
        write_callback("")
        write_callback("Вычислительный процесс:")
        write_callback(
            "Шаг       x          y          k1          k2          k3          k4          y_новое"
        )
        write_callback("─" * 85)

    iteration_data.append({"x": x, "y": y, "step": 0})

    for step in range(1, n_steps + 1):
        # Вычисляем коэффициенты Рунге-Кутта
        k1 = f(x, y)
        k2 = f(x + h / 2, y + h * k1 / 2)
        k3 = f(x + h / 2, y + h * k2 / 2)
        k4 = f(x + h, y + h * k3)

        # Вычисляем следующее значение
        y_next = y + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)

        # Сохраняем данные итерации
        iteration_data.append({"x": x + h, "y": y_next, "step": step})

        if verbose:
            write_callback(
                f"{step:<4} {x:>10.4f} {y:>10.6f} {k1:>10.6f} {k2:>10.6f} {k3:>10.6f} {k4:>10.6f} {y_next:>12.6f}"
            )

        # Обновляем значения для следующего шага
        x += h
        y = y_next

        # Проверяем выход за границы
        if x > b + 1e-10:
            break

    x_final = min(x, b)

    if verbose:
        write_callback("")
        write_callback(f"Решение получено в точке x = {x_final:.4f}")

    return (x_final, y), iteration_data


def calculate_exact_solution(x_values, exact_solution_func):
    """
    Вычисление точного решения
    """
    return [exact_solution_func(x) for x in x_values]


def calculate_local_errors(numerical_data, exact_solution_func):
    """
    Вычисление локальных погрешностей
    """
    errors = []
    for point in numerical_data:
        exact_y = exact_solution_func(point["x"])
        error = abs(point["y"] - exact_y)
        errors.append(error)
    return errors
