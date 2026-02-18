import numpy as np
from typing import List, Tuple, Callable, Optional


def newton_polynomial_derivative(
    x_points: List[float],
    y_points: List[float],
    x: float,
    order: int = 1,
    write_callback: Optional[Callable] = None,
) -> Tuple[float, List[float], Callable]:
    """Вычисление производной через интерполяционный полином Ньютона"""

    n = len(x_points)

    # Создаем таблицу разделенных разностей
    diff_table = [[0.0] * n for _ in range(n)]

    # Заполняем первый столбец значениями функции
    for i in range(n):
        diff_table[i][0] = y_points[i]

    # Вычисляем разделенные разности
    for j in range(1, n):
        if write_callback:
            write_callback(f"\n{j}-й порядок разностей:")

        for i in range(n - j):
            numerator = diff_table[i + 1][j - 1] - diff_table[i][j - 1]
            denominator = x_points[i + j] - x_points[i]
            diff_table[i][j] = numerator / denominator

            if write_callback:
                write_callback(
                    f"  f[x_{i},...,x_{i+j}] = (f[x_{i+1},...,x_{i+j}] - f[x_{i},...,x_{i+j-1}]) / (x_{i+j} - x_{i})"
                )
                write_callback(
                    f"  = ({diff_table[i+1][j-1]:.6f} - {diff_table[i][j-1]:.6f}) / ({x_points[i+j]:.1f} - {x_points[i]:.1f}) = {diff_table[i][j]:.6f}"
                )

    # Коэффициенты полинома Ньютона
    coefficients = [diff_table[0][i] for i in range(n)]

    if write_callback:
        write_callback("\nКОЭФФИЦИЕНТЫ ПОЛИНОМА НЬЮТОНА:")
        for i, coeff in enumerate(coefficients):
            write_callback(f"  a_{i} = {coeff:.8f}")

    # Функция для вычисления полинома Ньютона
    def newton_polynomial(x_val):
        result = coefficients[0]
        product_term = 1.0
        for i in range(1, n):
            product_term *= x_val - x_points[i - 1]
            result += coefficients[i] * product_term
        return result

    # Аналитическое дифференцирование полинома Ньютона
    if write_callback:
        write_callback(f"\nАНАЛИТИЧЕСКОЕ ДИФФЕРЕНЦИРОВАНИЕ:")
        write_callback("P(x) = a_0 + a_1*(x - x_0) + a_2*(x - x_0)(x - x_1) + ...")

    if order == 1:
        # Первая производная
        derivative = 0.0
        if write_callback:
            write_callback("P'(x) = a_1 + a_2*[(x - x_0) + (x - x_1)] + ...")

        for k in range(1, n):
            term_sum = 0.0
            # Сумма произведений (x - x_j) для всех j кроме одного
            for skip_index in range(k):
                product = 1.0
                for j in range(k):
                    if j != skip_index:
                        product *= x - x_points[j]
                term_sum += product

            derivative += coefficients[k] * term_sum
            if write_callback:
                write_callback(
                    f"  Слагаемое для k={k}: a_{k} * {term_sum:.6f} = {coefficients[k] * term_sum:.6f}"
                )

    elif order == 2:
        # Вторая производная
        derivative = 0.0
        if write_callback:
            write_callback("P''(x) = 2*a_2 + ...")

        for k in range(2, n):
            term_sum = 0.0
            # Для второй производной: сумма произведений без двух множителей
            for skip1 in range(k):
                for skip2 in range(skip1 + 1, k):
                    product = 1.0
                    for j in range(k):
                        if j != skip1 and j != skip2:
                            product *= x - x_points[j]
                    term_sum += product

            derivative += (
                coefficients[k] * term_sum * 2
            )  # 2 из-за двойного дифференцирования
            if write_callback:
                write_callback(
                    f"  Слагаемое для k={k}: 2 * a_{k} * {term_sum:.6f} = {2 * coefficients[k] * term_sum:.6f}"
                )

    else:
        raise ValueError("Поддерживаются только производные 1-го и 2-го порядка")

    return derivative, coefficients, newton_polynomial
