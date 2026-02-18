import tkinter as tk
from tkinter import ttk, messagebox
import math

from base_window import BaseMethodWindow
from math_utils import safe_float
from nonlinear_equations.core import (
    check_bisection_conditions,
    check_newton_conditions,
    bisection,
    newton,
    secant,
)
from nonlinear_equations.plot import plot_bisection, plot_newton, plot_secant


class FunctionRegistry:
    """Реестр функций для обеспечения масштабируемости"""

    FUNCTIONS = {
        "variant1": {
            "name": "f(x) = x - cos(x)",
            "function": lambda x: x - math.cos(x),
            "derivative": lambda x: 1 + math.sin(x),
            "default_params": {
                "bisection": {"a": 0.0, "b": 2.0},
                "secant": {"a": 0.0, "b": 2.0},
                "newton": {"a": 1.0},
            },
            "plot_range": lambda a, b: (a - 0.5, b + 0.5),
        },
        "variant2": {
            "name": "f(x) = x^4 - 13x^2 + 36 - 1/x",
            "function": lambda x: (
                x**4 - 13 * (x**2) + 36 - 1.0 / x if abs(x) > 1e-12 else float("inf")
            ),
            "derivative": lambda x: (
                4 * x**3 - 26 * x + 1.0 / (x**2) if abs(x) > 1e-12 else float("inf")
            ),
            "default_params": {
                "bisection": {"a": 1.0, "b": 2.0},
                "secant": {"a": 1.0, "b": 2.0},
                "newton": {"a": 1.0},
            },
            "plot_range": lambda a, b: (max(a - 1, 0.1), b + 1),
        },
    }

    @classmethod
    def get_function_names(cls):
        return [(data["name"], key) for key, data in cls.FUNCTIONS.items()]

    @classmethod
    def get_function_data(cls, func_type):
        return cls.FUNCTIONS.get(func_type)

    @classmethod
    def get_default_params(cls, func_type, method):
        data = cls.get_function_data(func_type)
        if data and method in data["default_params"]:
            return data["default_params"][method]
        return {}


class NonlinearEquationsWindows:
    @staticmethod
    def open_window(parent, method_title, method_key):
        NonlinearEquationsWindow(parent, method_title, method_key)


class NonlinearEquationsWindow(BaseMethodWindow):
    def __init__(self, parent, method_title, method_key):
        super().__init__(parent, title=f"Нелинейные уравнения (НУ) — {method_title}")
        self.method_key = method_key
        self.iteration_data = []
        self._build_method_ui()

    def _build_method_ui(self):
        # Выбор функции
        func_frame = ttk.Frame(self.controls)
        func_frame.pack(fill="x", pady=5)

        ttk.Label(func_frame, text="Выберите функцию:").pack(anchor="w")

        self.function_var = tk.StringVar(value="variant1")
        self.function_var.trace("w", self._on_function_change)

        functions_frame = ttk.Frame(func_frame)
        functions_frame.pack(fill="x", pady=2)

        for text, value in FunctionRegistry.get_function_names():
            ttk.Radiobutton(
                functions_frame, text=text, variable=self.function_var, value=value
            ).pack(anchor="w")

        # Параметры ввода
        param_frame = ttk.Frame(self.controls)
        param_frame.pack(fill="x", pady=4)

        def column_counter(start=0):
            while True:
                yield start
                start += 1

        col = column_counter()

        ttk.Label(param_frame, text="a:").grid(row=0, column=next(col), padx=2)

        self.e_a = ttk.Entry(param_frame, width=12)
        self.e_a.grid(row=0, column=next(col), padx=2)

        if self.method_key != "newton":
            ttk.Label(param_frame, text="b:").grid(row=0, column=next(col), padx=2)

            self.e_b = ttk.Entry(param_frame, width=12)
            self.e_b.grid(row=0, column=next(col), padx=2)

        ttk.Label(param_frame, text="Точность:").grid(row=0, column=next(col), padx=2)

        self.e_tol = ttk.Entry(param_frame, width=12)
        self.e_tol.grid(row=0, column=next(col), padx=2)
        self.e_tol.insert(0, "0.001")

        # Установка начальных значений
        self._update_default_params()

        run_btn = ttk.Button(self.run_frame, text="Запустить", command=self.run)
        run_btn.pack()

    def _on_function_change(self, *args):
        """Обработчик изменения выбранной функции"""
        self._update_default_params()

    def _update_default_params(self):
        """Обновление параметров по умолчанию при смене функции"""
        func_type = self.function_var.get()
        default_params = FunctionRegistry.get_default_params(func_type, self.method_key)

        if not default_params:
            return

        # Очищаем поля
        self.e_a.delete(0, tk.END)
        if hasattr(self, "e_b"):
            self.e_b.delete(0, tk.END)

        # Устанавливаем значения по умолчанию
        if "a" in default_params:
            self.e_a.insert(0, str(default_params["a"]))
        if "b" in default_params and hasattr(self, "e_b"):
            self.e_b.insert(0, str(default_params["b"]))

    def _get_function_data(self):
        """Получение данных о выбранной функции"""
        func_type = self.function_var.get()
        data = FunctionRegistry.get_function_data(func_type)
        if not data:
            raise ValueError(f"Неизвестная функция: {func_type}")
        return data

    def _get_function_name(self):
        """Получение имени функции для вывода"""
        data = self._get_function_data()
        return data["name"]

    def _get_plot_range(self, a, b):
        """Получение диапазона для построения графика"""
        data = self._get_function_data()
        return data["plot_range"](a, b)

    def f(self, x):
        """Вычисление значения функции"""
        data = self._get_function_data()
        return data["function"](x)

    def df(self, x):
        """Вычисление производной функции"""
        data = self._get_function_data()
        return data["derivative"](x)

    def run(self):
        """Запуск расчета"""
        self.clear_output()
        self.iteration_data = []

        method = self.method_key
        a_s = self.e_a.get().strip()
        tol = safe_float(self.e_tol.get(), 1e-3)

        try:
            # Вывод информации о выбранной функции
            func_name = self._get_function_name()
            self.write(f"Функция: {func_name}")

            # Получение параметров
            a = safe_float(a_s)

            if self.method_key in ["bisection", "secant"]:
                b_s = self.e_b.get().strip()
                b = safe_float(b_s)
            else:
                b = None

            if method == "bisection":
                if check_bisection_conditions(self.f, a, b, self.write):
                    root, self.iteration_data = bisection(self.f, a, b, tol, self.write)
                    self.plot(
                        lambda ax: plot_bisection(
                            self.f, ax, a, b, root, self.iteration_data
                        )
                    )

            elif method == "secant":
                root, self.iteration_data = secant(self.f, a, b, tol, self.write)
                self.plot(
                    lambda ax: plot_secant(self.f, ax, a, b, root, self.iteration_data)
                )

            elif method == "newton":
                if check_newton_conditions(self.f, self.df, a, self.write):
                    root, self.iteration_data = newton(
                        self.f, self.df, a, tol, self.write
                    )
                    self.plot(
                        lambda ax: plot_newton(self.f, ax, a, root, self.iteration_data)
                    )
            else:
                self.write("Неизвестный метод")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.write(f"Ошибка: {str(e)}")
