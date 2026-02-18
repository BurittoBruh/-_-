import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

from base_window import BaseMethodWindow
from table_widget import TableInput
from math_utils import safe_float
from function_interpolation.core import (
    lagrange_interpolation,
    newton_interpolation,
    cubic_spline_interpolation,
)
from function_interpolation.plot import (
    plot_lagrange,
    plot_newton,
    plot_cubic_spline,
)


class FunctionInterpolationWindows:
    @staticmethod
    def open_window(parent, method_title, method_key):
        FunctionInterpolationWindow(parent, method_title, method_key)


class FunctionInterpolationWindow(BaseMethodWindow):
    def __init__(self, parent, method_title, method_key):
        super().__init__(parent, title=f"Интерполяция функций — {method_title}")
        self.method_key = method_key
        self.points = []
        self._build_ui()

    def _build_ui(self):
        # Описание варианта
        desc_frame = ttk.Frame(self.controls)
        desc_frame.pack(fill="x", pady=5)

        # Параметры ввода точек
        points_frame = ttk.Frame(self.controls)
        points_frame.pack(fill="x", pady=5)

        # Управление размером таблицы
        size_frame = ttk.Frame(points_frame)
        size_frame.pack(fill="x", pady=2)

        ttk.Label(size_frame, text="n:").grid(row=0, column=0)
        self.e_n = ttk.Entry(size_frame, width=4)
        self.e_n.grid(row=0, column=1, padx=2)
        self.e_n.insert(0, "3")

        btn_size = ttk.Button(
            size_frame, text="Создать таблицу", command=self.create_table
        )
        btn_size.grid(row=0, column=2, padx=4)

        # Таблица для ввода точек
        ttk.Label(points_frame, text="          x                   f(x)").pack(
            anchor="w"
        )
        self.table = TableInput(points_frame, rows=3, cols=2)
        self.table.pack(fill="x", pady=5)

        # Целевая точка
        target_frame = ttk.Frame(self.controls)
        target_frame.pack(fill="x", pady=5)

        ttk.Label(target_frame, text="Точка для вычисления x:").grid(
            row=0, column=0, sticky="w"
        )

        self.target_entry = ttk.Entry(target_frame, width=12)
        self.target_entry.grid(row=0, column=1, padx=5)

        # Кнопка запуска
        run_btn = ttk.Button(self.run_frame, text="Вычислить", command=self.run)
        run_btn.pack()

        # Загружаем соответствующий вариант
        self._load_variant()

    def _load_variant(self):
        """Загрузка варианта в зависимости от метода"""
        if self.method_key == "lagrange":
            self._load_lagrange_variant()
        elif self.method_key == "newton":
            self._load_newton_variant()
        elif self.method_key == "spline":
            self._load_spline_variant()

    def _load_lagrange_variant(self):
        """Загрузка варианта для метода Лагранжа"""

        # Загружаем точки
        mat = [["5", "4"], ["6", "1"], ["7", "8"]]
        self.table.set_from_matrix(mat)
        self.e_n.delete(0, tk.END)
        self.e_n.insert(0, "3")

        # Устанавливаем целевую точку
        self.target_entry.delete(0, tk.END)
        self.target_entry.insert(0, "5.5")

    def _load_newton_variant(self):
        """Загрузка варианта для метода Ньютона"""

        # Загружаем точки
        mat = [["5", "4"], ["6", "1"], ["7", "8"]]
        self.table.set_from_matrix(mat)
        self.e_n.delete(0, tk.END)
        self.e_n.insert(0, "3")

        # Устанавливаем целевую точку
        self.target_entry.delete(0, tk.END)
        self.target_entry.insert(0, "5.5")

    def _load_spline_variant(self):
        """Загрузка варианта для кубического сплайна"""

        # Загружаем точки
        mat = [["2", "4"], ["3", "8"], ["4", "7"], ["5", "2"]]
        self.table.set_from_matrix(mat)
        self.e_n.delete(0, tk.END)
        self.e_n.insert(0, "4")

        # Устанавливаем целевую точку
        self.target_entry.delete(0, tk.END)
        self.target_entry.insert(0, "3.5")

    def create_table(self):
        """Создание таблицы заданного размера"""
        n = int(self.e_n.get() or 3)
        self.table.set_size(n, 2)

    def _parse_points(self):
        """Парсинг точек из таблицы"""
        data = self.table.get()
        points = []

        for r in data:
            try:
                x = safe_float(r[0])
                y = safe_float(r[1])
                points.append((x, y))
            except (ValueError, TypeError):
                continue

        # Сортируем точки по x
        points.sort(key=lambda p: p[0])
        return points

    def run(self):
        """Запуск расчета"""
        self.clear_output()

        try:
            # Парсим точки
            points = self._parse_points()
            if len(points) < 2:
                raise ValueError("Необходимо как минимум 2 точки для интерполяции")

            # Получаем целевую точку
            target_x = safe_float(self.target_entry.get())

            # Разделяем точки на x и y
            x_points = [p[0] for p in points]
            y_points = [p[1] for p in points]

            # Выводим информацию о задаче
            self.write(f"Узлы интерполяции: {len(points)} точек")
            self.write("x: " + " ".join([f"{x:.1f}" for x in x_points]))
            self.write("f(x): " + " ".join([f"{y:.1f}" for y in y_points]))
            self.write(f"Вычисление значения в точке x = {target_x}")
            self.write("")

            # Выполняем интерполяцию в зависимости от метода
            if self.method_key == "lagrange":
                self._run_lagrange(x_points, y_points, target_x)
            elif self.method_key == "newton":
                self._run_newton(x_points, y_points, target_x)
            elif self.method_key == "spline":
                self._run_spline(x_points, y_points, target_x)
            else:
                raise ValueError("Неизвестный метод интерполяции")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.write(f"Ошибка: {str(e)}")

    def _run_lagrange(self, x_points, y_points, target_x):
        """Запуск интерполяции Лагранжа"""
        result = lagrange_interpolation(x_points, y_points, target_x, self.write)

        self.write(f"РЕЗУЛЬТАТ: f({target_x}) = {result:.8f}")

        # Строим график
        self.plot(lambda ax: plot_lagrange(x_points, y_points, target_x, ax))

    def _run_newton(self, x_points, y_points, target_x):
        """Запуск интерполяции Ньютона"""
        result, coefficients = newton_interpolation(
            x_points, y_points, target_x, self.write
        )

        self.write("Коэффициенты полинома Ньютона:")
        for i, coeff in enumerate(coefficients):
            self.write(f"  a_{i} = {coeff:.8f}")

        self.write(f"РЕЗУЛЬТАТ: f({target_x}) = {result:.8f}")

        # Строим график
        self.plot(lambda ax: plot_newton(x_points, y_points, target_x, ax))

    def _run_spline(self, x_points, y_points, target_x):
        """Запуск сплайн-интерполяции"""
        result, spline_coeffs = cubic_spline_interpolation(
            x_points, y_points, target_x, self.write
        )

        self.write(f"РЕЗУЛЬТАТ: f({target_x}) = {result:.8f}")

        # Строим график
        self.plot(lambda ax: plot_cubic_spline(x_points, y_points, target_x, ax))
