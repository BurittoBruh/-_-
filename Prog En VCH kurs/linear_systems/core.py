from typing import List, Tuple, Optional, Callable
from math_utils import safe_float


def format_equation(row, var_names=None):
    """Форматирование уравнения в красивом виде"""
    if var_names is None:
        var_names = ["x1", "x2", "x3", "x4", "x5", "x7"]

    equation_parts = []
    for i, coeff in enumerate(row[:-1]):
        coeff_float = safe_float(coeff, 0.0)
        if abs(coeff_float) > 1e-10:  # не нулевой коэффициент
            sign = ""
            if coeff_float < 0:
                sign = "-"
                coeff_float = abs(coeff_float)
            elif equation_parts:
                sign = "+"

            coeff_str = f"{coeff_float:.3f}".rstrip("0").rstrip(".")
            if coeff_str == "1" and sign != "-":
                coeff_str = ""
            elif coeff_str == "1" and sign == "-":
                coeff_str = ""

            if sign and not equation_parts and coeff_float > 0:
                part = f"{sign if sign == '-' else ''}{coeff_str}{var_names[i]}"
            else:
                part = f" {sign} " if equation_parts else ""
                part += f"{coeff_str}{var_names[i]}" if coeff_str else var_names[i]
            equation_parts.append(part)

    # Правая часть
    rhs = safe_float(row[-1], 0.0)
    rhs_str = f"{rhs:.3f}".rstrip("0").rstrip(".")

    equation = "".join(equation_parts) + f" = {rhs_str}"
    return equation


def gaussian_elimination_with_steps(
    a: List[List[float]], b: List[float], write_func: Callable
):
    """Метод Гаусса с пошаговым выводом"""
    n = len(a)
    M = [row[:] + [b[i]] for i, row in enumerate(a)]

    write_func("Прямой ход (исключение Гаусса):")
    write_func("=" * 60)

    for k in range(n):
        write_func(f"\nШаг {k+1}:")

        # Выбор главного элемента
        maxrow = max(range(k, n), key=lambda i: abs(M[i][k]))
        if maxrow != k:
            write_func(f"  Перестановка строк {k+1} и {maxrow+1}")
            M[k], M[maxrow] = M[maxrow], M[k]

        write_func(f"  Главный элемент: M[{k+1},{k+1}] = {M[k][k]:.6f}")

        # Исключение
        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            write_func(f"  Исключение строки {i+1}: множитель = {factor:.6f}")

            for j in range(k, n + 1):
                old_val = M[i][j]
                M[i][j] -= factor * M[k][j]
                if j >= k:
                    write_func(
                        f"    M[{i+1},{j+1}] = {old_val:.6f} - {factor:.6f} * {M[k][j]:.6f} = {M[i][j]:.6f}"
                    )

        # Вывод текущей матрицы
        write_func(f"\n  Матрица после шага {k+1}:")
        for i in range(n):
            row_str = "  [ "
            for j in range(n + 1):
                row_str += f"{M[i][j]:10.6f} "
            row_str += "]"
            write_func(row_str)

    # Обратный ход
    write_func("\nОбратный ход (подстановка):")
    write_func("=" * 60)

    x = [0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n]
        write_func(f"\n  x_{i+1} = ( {s:.6f}")

        for j in range(i + 1, n):
            s -= M[i][j] * x[j]
            write_func(f" - {M[i][j]:.6f} * {x[j]:.6f}")

        x[i] = s / M[i][i]
        write_func(f" ) / {M[i][i]:.6f} = {x[i]:.6f}")

    return x


def jacobi_with_steps(
    a: List[List[float]],
    b: List[float],
    tol: float,
    max_iter: int,
    write_func: Callable,
):
    """Метод Якоби с пошаговым выводом"""
    n = len(a)
    x = [0.0] * n
    x_new = [0.0] * n

    write_func("Итерации метода Якоби:")
    write_func(
        "N" + "".join([f"      x_{i+1}       " for i in range(n)]) + "   Погрешность"
    )
    write_func("-" * (8 + n * 16))

    for iteration in range(1, max_iter + 1):
        max_error = 0.0

        for i in range(n):
            sum_ax = sum(a[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - sum_ax) / a[i][i]
            error = abs(x_new[i] - x[i])
            max_error = max(max_error, error)

        # Вывод текущей итерации
        iter_str = f"{iteration:<3}"
        for val in x_new:
            iter_str += f" {val:12.6f}"
        iter_str += f" {max_error:12.2e}"
        write_func(iter_str)

        # Проверка сходимости
        if max_error < tol:
            write_func(f"\nСходимость достигнута на итерации {iteration}")
            return x_new, iteration

        x = x_new[:]

    write_func(f"\nДостигнуто максимальное число итераций ({max_iter})")
    return x, max_iter


def gauss_seidel_with_steps(
    a: List[List[float]],
    b: List[float],
    tol: float,
    max_iter: int,
    write_func: Callable,
):
    """Метод Гаусса-Зейделя с пошаговым выводом"""
    n = len(a)
    x = [0.0] * n
    x_old = [0.0] * n

    write_func("Итерации метода Гаусса-Зейделя:")
    write_func(
        "N" + "".join([f"      x_{i+1}       " for i in range(n)]) + "   Погрешность"
    )
    write_func("-" * (8 + n * 16))

    for iteration in range(1, max_iter + 1):
        x_old = x[:]
        max_error = 0.0

        for i in range(n):
            sum1 = sum(a[i][j] * x[j] for j in range(i))
            sum2 = sum(a[i][j] * x_old[j] for j in range(i + 1, n))
            x[i] = (b[i] - sum1 - sum2) / a[i][i]
            error = abs(x[i] - x_old[i])
            max_error = max(max_error, error)

        # Вывод текущей итерации
        iter_str = f"{iteration:<3}"
        for val in x:
            iter_str += f" {val:12.6f}"
        iter_str += f" {max_error:12.2e}"
        write_func(iter_str)

        # Проверка сходимости
        if max_error < tol:
            write_func(f"\nСходимость достигнута на итерации {iteration}")
            return x, iteration

    write_func(f"\nДостигнуто максимальное число итераций ({max_iter})")
    return x, max_iter


def check_solution(
    a: List[List[float]], b: List[float], x: List[float], write_func: Callable
):
    """Проверка решения"""
    n = len(a)
    write_func("\nПроверка решения:")
    write_func("Уравнение    Вычислено    Ожидалось    Погрешность")
    write_func("-" * 55)

    max_error = 0.0
    for i in range(n):
        computed = sum(a[i][j] * x[j] for j in range(n))
        expected = b[i]
        error = abs(computed - expected)
        max_error = max(max_error, error)
        write_func(f"{i+1:^11} {computed:>11.6f} {expected:>11.6f} {error:>13.2e}")

    write_func(f"\nМаксимальная погрешность: {max_error:.2e}")


# linear_algebra.py - добавляем функции проверки сходимости


def check_diagonal_dominance(a: List[List[float]]) -> bool:
    """Проверка строгого диагонального преобладания"""
    n = len(a)
    for i in range(n):
        diag = abs(a[i][i])
        row_sum = sum(abs(a[i][j]) for j in range(n) if j != i)
        if diag <= row_sum:
            return False
    return True


def check_convergence_conditions(a: List[List[float]]) -> Tuple[bool, str]:
    """Проверка условий сходимости итерационных методов"""
    n = len(a)

    # Проверка строгого диагонального преобладания
    if check_diagonal_dominance(a):
        return (
            True,
            "Система имеет строгое диагональное преобладание - сходимость гарантирована",
        )

    # Проверка положительной определенности (упрощенная)
    try:
        # Проверяем, что все диагональные элементы положительны
        for i in range(n):
            if a[i][i] <= 0:
                return (
                    False,
                    f"Диагональный элемент a[{i+1},{i+1}] = {a[i][i]} не положителен",
                )

        # Упрощенная проверка симметричности и положительной определенности
        symmetric = all(
            abs(a[i][j] - a[j][i]) < 1e-10 for i in range(n) for j in range(n)
        )
        if symmetric:
            return True, "Система симметрична - сходимость возможна"

        return False, "Система не удовлетворяет достаточным условиям сходимости"

    except:
        return False, "Не удалось проверить условия сходимости"


def prepare_system_for_iterations(
    a: List[List[float]], b: List[float]
) -> Tuple[List[List[float]], List[float]]:
    """Подготовка системы для итерационных методов (перестановка строк)"""
    n = len(a)
    a_new = [row[:] for row in a]
    b_new = b[:]

    # Пытаемся добиться диагонального преобладания перестановкой строк
    for i in range(n):
        # Ищем строку с максимальным элементом в текущем столбце
        max_row = i
        for k in range(i + 1, n):
            if abs(a_new[k][i]) > abs(a_new[max_row][i]):
                max_row = k

        # Меняем строки местами
        if max_row != i:
            a_new[i], a_new[max_row] = a_new[max_row], a_new[i]
            b_new[i], b_new[max_row] = b_new[max_row], b_new[i]

    return a_new, b_new


# Обновляем итерационные методы с проверками
def jacobi_with_steps(
    a: List[List[float]],
    b: List[float],
    tol: float,
    max_iter: int,
    write_func: Callable,
):
    """Метод Якоби с пошаговым выводом и проверкой сходимости"""
    n = len(a)

    # Проверяем условия сходимости
    converges, message = check_convergence_conditions(a)
    write_func(f"Проверка сходимости: {message}")

    if not converges:
        write_func("ВНИМАНИЕ: Условия сходимости не выполнены!")
        write_func("Пытаемся подготовить систему...")
        a_prep, b_prep = prepare_system_for_iterations(a, b)
        converges_prep, message_prep = check_convergence_conditions(a_prep)

        if converges_prep:
            write_func(f"После подготовки: {message_prep}")
            a, b = a_prep, b_prep
        else:
            write_func("После подготовки условия сходимости все еще не выполнены")
            write_func("Метод может расходиться!")

    x = [0.0] * n
    x_new = [0.0] * n

    write_func("\nИтерации метода Якоби:")
    write_func(
        "N" + "".join([f"      x_{i+1}       " for i in range(n)]) + "   Погрешность"
    )
    write_func("-" * (8 + n * 16))

    for iteration in range(1, max_iter + 1):
        max_error = 0.0

        for i in range(n):
            sum_ax = sum(a[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - sum_ax) / a[i][i]
            error = abs(x_new[i] - x[i])
            max_error = max(max_error, error)

        # Вывод текущей итерации (ограничиваем вывод больших чисел)
        iter_str = f"{iteration:<3}"
        for val in x_new:
            if abs(val) > 1e10:
                iter_str += f" {val:12.2e}"
            else:
                iter_str += f" {val:12.6f}"
        iter_str += f" {max_error:12.2e}"
        write_func(iter_str)

        # Проверка сходимости
        if max_error < tol:
            write_func(f"\nСходимость достигнута на итерации {iteration}")
            return x_new, iteration

        # Проверка на расходимость
        if iteration > 10 and max_error > 1e10:
            write_func(f"\nПРЕДУПРЕЖДЕНИЕ: Метод расходится на итерации {iteration}")
            write_func("Рекомендуется использовать метод Гаусса")
            return x_new, iteration

        x = x_new[:]

    write_func(f"\nДостигнуто максимальное число итераций ({max_iter})")
    write_func("Метод не сошелся за указанное число итераций")
    return x, max_iter


def gauss_seidel_with_steps(
    a: List[List[float]],
    b: List[float],
    tol: float,
    max_iter: int,
    write_func: Callable,
):
    """Метод Гаусса-Зейделя с пошаговым выводом и проверкой сходимости"""
    n = len(a)

    # Проверяем условия сходимости
    converges, message = check_convergence_conditions(a)
    write_func(f"Проверка сходимости: {message}")

    if not converges:
        write_func("ВНИМАНИЕ: Условия сходимости не выполнены!")
        write_func("Пытаемся подготовить систему...")
        a_prep, b_prep = prepare_system_for_iterations(a, b)
        converges_prep, message_prep = check_convergence_conditions(a_prep)

        if converges_prep:
            write_func(f"После подготовки: {message_prep}")
            a, b = a_prep, b_prep
        else:
            write_func("После подготовки условия сходимости все еще не выполнены")
            write_func("Метод может расходиться!")

    x = [0.0] * n
    x_old = [0.0] * n

    write_func("\nИтерации метода Гаусса-Зейделя:")
    write_func(
        "N" + "".join([f"      x_{i+1}       " for i in range(n)]) + "   Погрешность"
    )
    write_func("-" * (8 + n * 16))

    for iteration in range(1, max_iter + 1):
        x_old = x[:]
        max_error = 0.0

        for i in range(n):
            sum1 = sum(a[i][j] * x[j] for j in range(i))
            sum2 = sum(a[i][j] * x_old[j] for j in range(i + 1, n))
            x[i] = (b[i] - sum1 - sum2) / a[i][i]
            error = abs(x[i] - x_old[i])
            max_error = max(max_error, error)

        # Вывод текущей итерации (ограничиваем вывод больших чисел)
        iter_str = f"{iteration:<3}"
        for val in x:
            if abs(val) > 1e10:
                iter_str += f" {val:12.2e}"
            else:
                iter_str += f" {val:12.6f}"
        iter_str += f" {max_error:12.2e}"
        write_func(iter_str)

        # Проверка сходимости
        if max_error < tol:
            write_func(f"\nСходимость достигнута на итерации {iteration}")
            return x, iteration

        # Проверка на расходимость
        if iteration > 10 and max_error > 1e10:
            write_func(f"\nПРЕДУПРЕЖДЕНИЕ: Метод расходится на итерации {iteration}")
            write_func("Рекомендуется использовать метод Гаусса")
            return x, iteration

    write_func(f"\nДостигнуто максимальное число итераций ({max_iter})")
    write_func("Метод не сошелся за указанное число итераций")
    return x, max_iter
