import math


def rectangles_method(f, a, b, n, write_callback):
    """Метод прямоугольников (правых)"""
    integration_data = []
    h = (b - a) / n
    total = 0.0

    write_callback(f"Шаг h = (b - a) / n = ({b} - {a}) / {n} = {h:.6f}")
    write_callback("\nИтерации:")
    write_callback("i     x_i         f(x_i)       Площадь")
    write_callback("-" * 45)

    for i in range(n):
        x_i = a + (i + 1) * h  # Правые прямоугольники
        f_x = f(x_i)
        area = f_x * h
        total += area

        integration_data.append(
            {
                "iteration": i + 1,
                "x_left": a + i * h,
                "x_right": x_i,
                "x_mid": (a + i * h + x_i) / 2,
                "f_value": f_x,
                "area": area,
                "total": total,
                "h": h,
            }
        )

        write_callback(f"{i+1:<3} {x_i:>10.6f} {f_x:>10.6f} {area:>12.6f}")

    write_callback(f"\nСумма площадей: {total:.8f}")
    return total, integration_data


def trapezoidal_method(f, a, b, n, write_callback):
    """Метод трапеций"""
    integration_data = []
    h = (b - a) / n
    total = 0.0

    write_callback(f"Шаг h = (b - a) / n = ({b} - {a}) / {n} = {h:.6f}")
    write_callback("\nИтерации:")
    write_callback("i     x_i         x_{i+1}     f(x_i)     f(x_{i+1})   Площадь")
    write_callback("-" * 65)

    # Первая точка
    x_prev = a
    f_prev = f(x_prev)

    for i in range(1, n + 1):
        x_curr = a + i * h
        f_curr = f(x_curr)
        area = (f_prev + f_curr) * h / 2
        total += area

        integration_data.append(
            {
                "iteration": i,
                "x_left": x_prev,
                "x_right": x_curr,
                "f_left": f_prev,
                "f_right": f_curr,
                "area": area,
                "total": total,
                "h": h,
            }
        )

        write_callback(
            f"{i:<3} {x_prev:>10.6f} {x_curr:>10.6f} {f_prev:>10.6f} {f_curr:>10.6f} {area:>12.6f}"
        )

        x_prev, f_prev = x_curr, f_curr

    write_callback(f"\nСумма площадей трапеций: {total:.8f}")
    return total, integration_data


def simpson_method(f, a, b, n, write_callback):
    """Метод Симпсона"""
    original_n = n
    if n % 2 != 0:
        n += 1

    integration_data = []
    parabola_data = []
    h = (b - a) / n
    total = f(a) + f(b)

    write_callback(f"Шаг h = (b - a) / n = ({b} - {a}) / {n} = {h:.6f}")
    write_callback("\nИтерации:")
    write_callback("i       x_i         f(x_i)       Коэфф.     Вклад")
    write_callback("-" * 55)

    # Добавляем начальную точку
    integration_data.append(
        {
            "iteration": 0,
            "x": a,
            "f_value": f(a),
            "coefficient": 1,
            "contribution": f(a),
        }
    )

    write_callback(f"{0:<3} {a:>10.6f} {f(a):>10.6f} {1:>10} {f(a):>12.6f}")

    # Обрабатываем внутренние точки
    for i in range(1, n):
        x = a + i * h
        f_x = f(x)

        if i % 2 == 1:  # Нечетные индексы
            coefficient = 4
        else:  # Четные индексы
            coefficient = 2

        contribution = coefficient * f_x
        total += contribution

        integration_data.append(
            {
                "iteration": i,
                "x": x,
                "f_value": f_x,
                "coefficient": coefficient,
                "contribution": contribution,
            }
        )

        write_callback(
            f"{i:<3} {x:>10.6f} {f_x:>10.6f} {coefficient:>10} {contribution:>12.6f}"
        )

    # Добавляем конечную точку
    integration_data.append(
        {
            "iteration": n,
            "x": b,
            "f_value": f(b),
            "coefficient": 1,
            "contribution": f(b),
        }
    )

    write_callback(f"{n:<3} {b:>10.6f} {f(b):>10.6f} {1:>10} {f(b):>12.6f}")

    for i in range(0, n, 2):
        if i + 2 > n:
            break

        x0 = a + i * h
        x1 = a + (i + 1) * h
        x2 = a + (i + 2) * h

        f0 = f(x0)
        f1 = f(x1)
        f2 = f(x2)

        # Коэффициенты параболы через три точки
        A = (f0 - 2 * f1 + f2) / (2 * h * h)
        B = (f2 - f0) / (2 * h)
        C = f1

        parabola_data.append(
            {
                "segment": i // 2 + 1,
                "x0": x0,
                "x1": x1,
                "x2": x2,
                "f0": f0,
                "f1": f1,
                "f2": f2,
                "A": A,
                "B": B,
                "C": C,
                "x_range": (x0, x2),
            }
        )

    result = total * h / 3
    write_callback(f"\nСумма с коэффициентами: {total:.8f}")
    write_callback(f"Результат: ({total}) * ({h}) / 3 = {result:.8f}")

    # Сохраняем оригинальное n и данные парабол для визуализации
    integration_data.append(
        {"original_n": original_n, "actual_n": n, "parabolas": parabola_data}
    )

    return result, integration_data
