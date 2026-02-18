import numpy as np
import math


def check_simple_iteration_conditions(phi1, phi2, x0, y0, write_callback):
    """Проверка условий применимости метода простых итераций"""
    write_callback("Проверка условий метода простых итераций:")

    # Проверяем значения функций в начальной точке
    phi1_val = phi1(x0, y0)
    phi2_val = phi2(x0, y0)

    write_callback(f"φ1({x0:.6f}, {y0:.6f}) = {phi1_val:.6f}")
    write_callback(f"φ2({x0:.6f}, {y0:.6f}) = {phi2_val:.6f}")

    # Проверяем, что начальное приближение не слишком далеко от решения
    if abs(phi1_val - x0) > 10 or abs(phi2_val - y0) > 10:
        write_callback(
            "Предупреждение: начальное приближение может быть слишком далеко от решения"
        )

    write_callback("Условия проверены, начинаем итерации")
    return True


def check_newton_system_conditions(f1, f2, jacobian_func, x0, y0, write_callback):
    """Проверка условий применимости метода Ньютона для систем"""
    write_callback("Проверка условий метода Ньютона для систем:")

    try:
        # Проверяем значения функций в начальной точке
        f1_val = f1(x0, y0)
        f2_val = f2(x0, y0)
        write_callback(f"f1({x0:.6f}, {y0:.6f}) = {f1_val:.6f}")
        write_callback(f"f2({x0:.6f}, {y0:.6f}) = {f2_val:.6f}")

        # Проверяем якобиан
        J = jacobian_func(x0, y0)
        det_J = J[0][0] * J[1][1] - J[0][1] * J[1][0]
        write_callback(f"Якобиан в начальной точке:")
        write_callback(f"  [{J[0][0]:.6f}  {J[0][1]:.6f}]")
        write_callback(f"  [{J[1][0]:.6f}  {J[1][1]:.6f}]")
        write_callback(f"Определитель якобиана: {det_J:.6f}")

        if abs(det_J) < 1e-12:
            write_callback("Предупреждение: определитель якобиана близок к нулю")
            return False

        return True

    except Exception as e:
        write_callback(f"Ошибка при проверке условий: {str(e)}")
        return False


def simple_iteration_system(phi1, phi2, f1, f2, x0, y0, tol, write_callback):
    """Метод простых итераций для систем нелинейных уравнений"""
    iteration_data = []
    x, y = x0, y0

    write_callback("\nИтерации метода простых итераций:")
    write_callback(
        "N       x_n          y_n          φ1(x,y)     φ2(x,y)     |Δx|        |Δy|"
    )
    write_callback("-" * 85)

    for iter_count in range(1, 1001):
        # Сохраняем предыдущие значения
        x_prev, y_prev = x, y

        # Вычисляем новые значения
        x_new = phi1(x_prev, y_prev)
        y_new = phi2(x_prev, y_prev)

        # Вычисляем невязки
        f1_val = f1(x_new, y_new)
        f2_val = f2(x_new, y_new)

        # Вычисляем изменения
        dx = abs(x_new - x_prev)
        dy = abs(y_new - y_prev)

        iteration_data.append(
            {
                "iteration": iter_count,
                "x": x_prev,
                "y": y_prev,
                "x_new": x_new,
                "y_new": y_new,
                "f1": f1_val,
                "f2": f2_val,
                "dx": dx,
                "dy": dy,
            }
        )

        write_callback(
            f"{iter_count:<3} {x_prev:>12.6f} {y_prev:>12.6f} {x_new:>12.6f} {y_new:>12.6f} {dx:>12.2e} {dy:>12.2e}"
        )

        # Проверка условия остановки
        if dx < tol and dy < tol:
            # Округляем результат в зависимости от точности
            rounded_x = round(x_new, -int(np.log10(tol)))
            rounded_y = round(y_new, -int(np.log10(tol)))

            write_callback(f"\nРезультат: x = {rounded_x:.8f}, y = {rounded_y:.8f}")
            write_callback(f"Итераций: {iter_count}")
            write_callback(f"Невязки: f1(x,y) = {f1_val:.2e}, f2(x,y) = {f2_val:.2e}")

            return (rounded_x, rounded_y), iteration_data

        x, y = x_new, y_new

    write_callback("Достигнуто максимальное число итераций")
    rounded_x = round(x, -int(np.log10(tol)))
    rounded_y = round(y, -int(np.log10(tol)))
    return (rounded_x, rounded_y), iteration_data


def newton_system(f1, f2, jacobian_func, x0, y0, tol, write_callback):
    """Метод Ньютона для систем нелинейных уравнений"""
    iteration_data = []
    x, y = x0, y0

    write_callback("\nИтерации метода Ньютона:")
    write_callback(
        "N       x_n          y_n          f1(x,y)     f2(x,y)     |Δx|        |Δy|"
    )
    write_callback("-" * 85)

    for iter_count in range(1, 1001):
        # Вычисляем значения функций
        f1_val = f1(x, y)
        f2_val = f2(x, y)

        # Вычисляем якобиан
        J = jacobian_func(x, y)
        det_J = J[0][0] * J[1][1] - J[0][1] * J[1][0]

        if abs(det_J) < 1e-15:
            write_callback("Определитель якобиана близок к нулю - остановка")
            break

        # Решаем линейную систему J * [dx, dy] = -F
        dx = (-f1_val * J[1][1] + f2_val * J[0][1]) / det_J
        dy = (f1_val * J[1][0] - f2_val * J[0][0]) / det_J

        # Сохраняем данные итерации
        iteration_data.append(
            {
                "iteration": iter_count,
                "x": x,
                "y": y,
                "f1": f1_val,
                "f2": f2_val,
                "dx": dx,
                "dy": dy,
                "jacobian": J,
            }
        )

        write_callback(
            f"{iter_count:<3} {x:>12.6f} {y:>12.6f} {f1_val:>12.2e} {f2_val:>12.2e} {abs(dx):>12.2e} {abs(dy):>12.2e}"
        )

        # Обновляем значения
        x_new = x + dx
        y_new = y + dy

        # Проверка условия остановки
        if abs(dx) < tol and abs(dy) < tol:
            # Округляем результат в зависимости от точности
            rounded_x = round(x_new, -int(np.log10(tol)))
            rounded_y = round(y_new, -int(np.log10(tol)))

            f1_final = f1(rounded_x, rounded_y)
            f2_final = f2(rounded_x, rounded_y)

            write_callback(f"\nРезультат: x = {rounded_x:.8f}, y = {rounded_y:.8f}")
            write_callback(f"Итераций: {iter_count}")
            write_callback(
                f"Невязки: f1(x,y) = {f1_final:.2e}, f2(x,y) = {f2_final:.2e}"
            )

            return (rounded_x, rounded_y), iteration_data

        x, y = x_new, y_new

    write_callback("Достигнуто максимальное число итераций")
    rounded_x = round(x, -int(np.log10(tol)))
    rounded_y = round(y, -int(np.log10(tol)))
    return (rounded_x, rounded_y), iteration_data
