import numpy as np


def check_bisection_conditions(f, a, b, write_callback):
    """Проверка условий применимости метода бисекции"""
    fa = f(a)
    fb = f(b)

    write_callback("Проверка условий метода бисекции:")
    write_callback(f"f({a}) = {fa:.6f}, f({b}) = {fb:.6f}")
    write_callback(f"f(a)*f(b) = {fa * fb:.6f}")

    if fa * fb > 0:
        write_callback("Условие f(a)*f(b) < 0 не выполнено")
        return False
    write_callback("Условие применимости выполнено")
    return True


def check_newton_conditions(f, df, x0, write_callback):
    """Проверка условий применимости метода Ньютона"""
    try:
        df_x0 = df(x0)
        write_callback(f"f'({x0}) = {df_x0:.6f}")
        if abs(df_x0) < 1e-12:
            write_callback("Производная близка к нулю")
            return False
        return True
    except:
        write_callback("Ошибка вычисления производной")
        return False


def bisection(f, a, b, tol, write_callback):
    """Метод половинного деления"""
    iteration_data = []
    iter_count = 0

    write_callback("\nИтерации метода бисекции:")
    write_callback("N       a            b            c            f(c)         |b-a|")
    write_callback("-" * 70)

    fa = f(a)
    fb = f(b)

    while abs(b - a) / 2 > tol and iter_count < 1000:
        iter_count += 1
        c = (a + b) / 2
        fc = f(c)

        iteration_data.append(
            {
                "iteration": iter_count,
                "a": a,
                "b": b,
                "c": c,
                "fa": fa,
                "fb": fb,
                "fc": fc,
                "interval": abs(b - a),
            }
        )

        write_callback(
            f"{iter_count:<3} {a:>12.6f} {b:>12.6f} {c:>12.6f} {fc:>12.2e} {abs(b-a):>12.2e}"
        )

        if fc == 0:
            return round(c, -int(np.log10(tol))), iteration_data

        if fa * fc < 0:
            b = c
            fb = fc  # Сохраняем вычисленное значение
        else:
            a = c
            fa = fc  # Сохраняем вычисленное значение

    root = (a + b) / 2
    # Округляем результат в зависимости от точности
    rounded_root = round(root, -int(np.log10(tol)))
    write_callback(f"\nРезультат: x = {rounded_root:.8f}")
    write_callback(f"Итераций: {iter_count}")
    write_callback(f"f(x) = {f(rounded_root):.2e}")
    return rounded_root, iteration_data


def newton(f, df, x0, tol, write_callback):
    """Метод Ньютона"""
    iteration_data = []
    x = x0

    write_callback("\nИтерации метода Ньютона:")
    write_callback("N       x_n          f(x_n)       f'(x_n)      x_{n+1}")
    write_callback("-" * 70)

    for iter_count in range(1, 1001):
        fx = f(x)
        dfx = df(x)

        iteration_data.append({"iteration": iter_count, "x": x, "fx": fx, "dfx": dfx})

        if abs(dfx) < 1e-12:
            write_callback("Производная близка к нулю")
            return round(x, -int(np.log10(tol))), iteration_data

        x_new = x - fx / dfx
        write_callback(
            f"{iter_count:<3} {x:>12.6f} {fx:>12.2e} {dfx:>12.6f} {x_new:>12.6f}"
        )

        if abs(x_new - x) < tol:
            # Округляем результат в зависимости от точности
            rounded_root = round(x_new, -int(np.log10(tol)))
            write_callback(f"\nРезультат: x = {rounded_root:.8f}")
            write_callback(f"Итераций: {iter_count}")
            write_callback(f"f(x) = {f(rounded_root):.2e}")
            return rounded_root, iteration_data

        x = x_new

    write_callback("Достигнуто максимальное число итераций")
    return round(x, -int(np.log10(tol))), iteration_data


def secant(f, x0, x1, tol, write_callback):
    """Метод хорд"""
    iteration_data = []
    iter_count = 0

    write_callback("\nИтерации метода хорд:")
    write_callback("N       x_n          x_{n+1}      x_{n+2}      f(x_{n+2})")
    write_callback("-" * 70)

    for iter_count in range(1, 1001):
        f0 = f(x0)
        f1 = f(x1)

        iteration_data.append(
            {"iteration": iter_count, "x0": x0, "x1": x1, "f0": f0, "f1": f1}
        )

        if abs(f1 - f0) < 1e-12:
            write_callback("Значения функции слишком близки")
            return round(x1, -int(np.log10(tol))), iteration_data

        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        write_callback(
            f"{iter_count:<3} {x0:>12.6f} {x1:>12.6f} {x2:>12.6f} {f(x2):>12.2e}"
        )

        if abs(x2 - x1) < tol:
            # Округляем результат в зависимости от точности
            rounded_root = round(x2, -int(np.log10(tol)))
            write_callback(f"\nРезультат: x = {rounded_root}")
            write_callback(f"Итераций: {iter_count}")
            write_callback(f"f(x) = {f(rounded_root):.2e}")
            return rounded_root, iteration_data

        x0, x1 = x1, x2

    write_callback("Достигнуто максимальное число итераций")
    return round(x1, -int(np.log10(tol))), iteration_data
