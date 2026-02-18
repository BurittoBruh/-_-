import numpy as np
from typing import List, Tuple, Callable, Optional


def lagrange_interpolation(
    x_points: List[float], y_points: List[float], x: float, write_callback=None
) -> float:
    """Интерполяционный многочлен Лагранжа"""
    if write_callback:
        write_callback("Построение интерполяционного многочлена Лагранжа:")
        write_callback(f"Узлы интерполяции: x = {x_points}, f(x) = {y_points}")
        write_callback("Формула Лагранжа: L(x) = Σ [y_i * l_i(x)]")
        write_callback("где l_i(x) = Π [(x - x_j) / (x_i - x_j)], j ≠ i")
        write_callback("\nВычисление базисных полиномов:")

    n = len(x_points)
    result = 0.0

    for i in range(n):
        term = y_points[i]
        if write_callback:
            write_callback(f"\nСлагаемое для i={i} (y_{i} = {y_points[i]}):")

        for j in range(n):
            if i != j:
                factor = (x - x_points[j]) / (x_points[i] - x_points[j])
                term *= factor
                if write_callback:
                    write_callback(
                        f"  множитель (x - x_{j})/(x_{i} - x_{j}) = ({x} - {x_points[j]})/({x_points[i]} - {x_points[j]}) = {factor:.6f}"
                    )

        result += term
        if write_callback:
            write_callback(f"  итого слагаемое: {term:.6f}")

    if write_callback:
        write_callback(f"\nИтоговое значение L({x}) = {result:.6f}")

    return result


def newton_interpolation(
    x_points: List[float], y_points: List[float], x: float, write_callback=None
) -> Tuple[float, List[float]]:
    """Интерполяционный многочлен Ньютона с разделенными разностями"""
    if write_callback:
        write_callback("Построение интерполяционного многочлена Ньютона:")
        write_callback(f"Узлы интерполяции: x = {x_points}, f(x) = {y_points}")
        write_callback("Метод разделенных разностей:")

    n = len(x_points)

    # Создаем таблицу разделенных разностей
    diff_table = [[0.0] * n for _ in range(n)]

    # Заполняем первый столбец значениями функции
    for i in range(n):
        diff_table[i][0] = y_points[i]

    if write_callback:
        write_callback("\nТаблица разделенных разностей:")
        write_callback(
            "i\tx_i\tf[x_i]"
            + "".join([f"\tf[{', '.join(['x_i']*k)}]" for k in range(1, n)])
        )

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

    # Вычисляем значение полинома Ньютона
    result = diff_table[0][0]
    product_term = 1.0
    coefficients = [diff_table[0][0]]

    if write_callback:
        write_callback(f"\nВычисление P({x}):")
        write_callback(f"Начальное значение: {result:.6f}")

    for i in range(1, n):
        product_term *= x - x_points[i - 1]
        term = diff_table[0][i] * product_term
        result += term
        coefficients.append(diff_table[0][i])

        if write_callback:
            write_callback(
                f"Слагаемое {i}: f[x_0,...,x_{i}] * Π(x - x_j) = {diff_table[0][i]:.6f} * {product_term:.6f} = {term:.6f}"
            )
            write_callback(f"Текущая сумма: {result:.6f}")

    if write_callback:
        write_callback(f"Итоговое значение P({x}) = {result:.6f}")

    return result, coefficients


def cubic_spline_interpolation(
    x_points: List[float], y_points: List[float], x: float, write_callback=None
) -> Tuple[float, List[dict]]:
    """Кубический сплайн с естественными граничными условиями"""
    if write_callback:
        write_callback("Построение кубического сплайна:")
        write_callback(f"Узлы: x = {x_points}, f(x) = {y_points}")
        write_callback("Естественные граничные условия: S''(x_0) = S''(x_n) = 0")

    n = len(x_points)
    if n < 2:
        return y_points[0] if y_points else 0.0, []

    # Вычисляем шаги
    h = [x_points[i + 1] - x_points[i] for i in range(n - 1)]

    if write_callback:
        write_callback(f"\nШаги h_i = x_{{i+1}} - x_i: {h}")

    # Создаем систему уравнений для вторых производных
    A = np.zeros((n, n))
    b = np.zeros(n)

    # Естественные граничные условия
    A[0][0] = 1.0
    A[n - 1][n - 1] = 1.0

    # Заполняем внутренние точки
    for i in range(1, n - 1):
        A[i][i - 1] = h[i - 1]
        A[i][i] = 2 * (h[i - 1] + h[i])
        A[i][i + 1] = h[i]
        b[i] = 3 * (
            (y_points[i + 1] - y_points[i]) / h[i]
            - (y_points[i] - y_points[i - 1]) / h[i - 1]
        )

    if write_callback:
        write_callback("\nСистема уравнений для M_i (вторых производных):")
        for i in range(n):
            eq = f"Ур-ние {i}: "
            terms = []
            for j in range(n):
                if abs(A[i][j]) > 1e-10:
                    terms.append(f"{A[i][j]:.2f}*M_{j}")
            eq += " + ".join(terms) + f" = {b[i]:.6f}"
            write_callback(eq)

    # Решаем систему
    try:
        M = np.linalg.solve(A, b)
    except np.linalg.LinAlgError:
        # Если система вырождена, используем псевдообратную матрицу
        M = np.linalg.pinv(A) @ b

    # Вычисляем коэффициенты сплайна
    spline_coeffs = []
    for i in range(n - 1):
        a = y_points[i]
        b = (y_points[i + 1] - y_points[i]) / h[i] - h[i] * (2 * M[i] + M[i + 1]) / 3
        c = M[i]
        d = (M[i + 1] - M[i]) / (3 * h[i])

        spline_coeffs.append(
            {
                "a": a,
                "b": b,
                "c": c,
                "d": d,
                "x_start": x_points[i],
                "x_end": x_points[i + 1],
            }
        )

    if write_callback:
        write_callback("\nКоэффициенты кубического сплайна:")
        for i, coeff in enumerate(spline_coeffs):
            write_callback(f"Сегмент {i} [{x_points[i]}, {x_points[i+1]}]:")
            write_callback(f"  a_{i} = {coeff['a']:.6f}")
            write_callback(f"  b_{i} = {coeff['b']:.6f}")
            write_callback(f"  c_{i} = {coeff['c']:.6f}")
            write_callback(f"  d_{i} = {coeff['d']:.6f}")
            write_callback(
                f"  S_{i}(x) = {coeff['a']:.6f} + {coeff['b']:.6f}(x - {x_points[i]:.1f}) + {coeff['c']:.6f}(x - {x_points[i]:.1f})^2 + {coeff['d']:.6f}(x - {x_points[i]:.1f})^3"
            )

    # Находим значение в точке x
    result = 0.0
    segment_found = False

    for i, coeff in enumerate(spline_coeffs):
        if coeff["x_start"] <= x <= coeff["x_end"]:
            dx = x - coeff["x_start"]
            result = (
                coeff["a"] + coeff["b"] * dx + coeff["c"] * dx**2 + coeff["d"] * dx**3
            )
            segment_found = True

            if write_callback:
                write_callback(
                    f"\nТочка x={x} находится в сегменте {i} [{coeff['x_start']}, {coeff['x_end']}]"
                )
                write_callback(
                    f"S_{i}({x}) = {coeff['a']:.6f} + {coeff['b']:.6f}*{dx:.1f} + {coeff['c']:.6f}*{dx:.1f}^2 + {coeff['d']:.6f}*{dx:.1f}^3 = {result:.6f}"
                )
            break

    if not segment_found:
        # Экстраполяция - используем первый или последний сегмент
        if x < x_points[0]:
            coeff = spline_coeffs[0]
            dx = x - coeff["x_start"]
            result = (
                coeff["a"] + coeff["b"] * dx + coeff["c"] * dx**2 + coeff["d"] * dx**3
            )
            if write_callback:
                write_callback(f"Экстраполяция слева: используется сегмент 0")
        else:
            coeff = spline_coeffs[-1]
            dx = x - coeff["x_start"]
            result = (
                coeff["a"] + coeff["b"] * dx + coeff["c"] * dx**2 + coeff["d"] * dx**3
            )
            if write_callback:
                write_callback(f"Экстраполяция справа: используется сегмент {n-2}")

    return result, spline_coeffs
