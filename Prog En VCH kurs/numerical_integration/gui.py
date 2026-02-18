import tkinter as tk
from tkinter import ttk, messagebox
import math

from base_window import BaseMethodWindow
from math_utils import safe_float
from numerical_integration.core import (
    rectangles_method,
    trapezoidal_method,
    simpson_method,
)
from numerical_integration.plot import (
    plot_rectangles,
    plot_trapezoidal,
    plot_simpson,
)


class FunctionRegistry:
    """Реестр функций для обеспечения масштабируемости"""

    FUNCTIONS = {
        "rational": {
            "name": "1/(x² + 9)",
            "function": lambda x: 1.0 / (x**2 + 9),
            "default_params": {"a": 1.0, "b": 3.0, "n": 5},
            "display_text": "∫ dx/(x²+9)",
        },
        "sinusoidal": {
            "name": "sin(x) + 0.5",
            "function": lambda x: math.sin(x) + 0.5,
            "default_params": {"a": 0.0, "b": 2 * math.pi, "n": 6},
            "display_text": "∫ (sin(x) + 0.5) dx",
        },
        "sqrt": {
            "name": "√(x + 2)",
            "function": lambda x: math.sqrt(x + 2),
            "default_params": {"a": 2.0, "b": 8.0, "n": 8},
            "display_text": "∫ √(x+2) dx",
        },
    }

    @classmethod
    def get_function_names(cls):
        return [(data["name"], key) for key, data in cls.FUNCTIONS.items()]

    @classmethod
    def get_function_data(cls, func_type):
        return cls.FUNCTIONS.get(func_type)

    @classmethod
    def get_default_params(cls, func_type):
        data = cls.get_function_data(func_type)
        if data and "default_params" in data:
            return data["default_params"]
        return {}


class NumericalIntegrationWindows:
    @staticmethod
    def open_window(parent, method_title, method_key):
        NumericalIntegrationWindow(parent, method_title, method_key)


class NumericalIntegrationWindow(BaseMethodWindow):
    def __init__(self, parent, method_title, method_key):
        super().__init__(parent, title=f"Численное интегрирование — {method_title}")
        self.method_key = method_key
        self.integration_data = []
        self._build_method_ui()

    def _build_method_ui(self):
        # Выбор функции
        func_frame = ttk.Frame(self.controls)
        func_frame.pack(fill="x", pady=5)

        ttk.Label(
            func_frame, text="Выберите функцию:", font=("Arial", 10, "bold")
        ).pack(anchor="w")

        self.function_var = tk.StringVar(value="rational")
        self.function_var.trace("w", self._on_function_change)

        functions_frame = ttk.Frame(func_frame)
        functions_frame.pack(fill="x", pady=2)

        for text, value in FunctionRegistry.get_function_names():
            ttk.Radiobutton(
                functions_frame, text=text, variable=self.function_var, value=value
            ).pack(anchor="w")

        # Отображение формулы интеграла
        formula_frame = ttk.Frame(self.controls)
        formula_frame.pack(fill="x", pady=5)

        self.formula_label = ttk.Label(
            formula_frame, text="", font=("Arial", 10), justify="left"
        )
        self.formula_label.pack(anchor="w")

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

        ttk.Label(param_frame, text="b:").grid(row=0, column=next(col), padx=2)
        self.e_b = ttk.Entry(param_frame, width=12)
        self.e_b.grid(row=0, column=next(col), padx=2)

        ttk.Label(param_frame, text="n:").grid(row=0, column=next(col), padx=2)
        self.e_n = ttk.Entry(param_frame, width=12)
        self.e_n.grid(row=0, column=next(col), padx=2)

        # Установка начальных значений
        self._update_default_params()
        self._update_formula_display()

        run_btn = ttk.Button(
            self.run_frame, text="Вычислить интеграл", command=self.run
        )
        run_btn.pack()

    def _on_function_change(self, *args):
        """Обработчик изменения выбранной функции"""
        self._update_default_params()
        self._update_formula_display()

    def _update_default_params(self):
        """Обновление параметров по умолчанию при смене функции"""
        func_type = self.function_var.get()
        default_params = FunctionRegistry.get_default_params(func_type)

        if not default_params:
            return

        # Очищаем поля
        self.e_a.delete(0, tk.END)
        self.e_b.delete(0, tk.END)
        self.e_n.delete(0, tk.END)

        # Устанавливаем значения по умолчанию
        if "a" in default_params:
            self.e_a.insert(0, str(default_params["a"]))
        if "b" in default_params:
            self.e_b.insert(0, str(default_params["b"]))
        if "n" in default_params:
            self.e_n.insert(0, str(default_params["n"]))

    def _update_formula_display(self):
        """Обновление отображения формулы для выбранной функции"""
        func_type = self.function_var.get()
        data = FunctionRegistry.get_function_data(func_type)

        if data:
            formula_text = f"Функция: {data['display_text']}"
            self.formula_label.config(text=formula_text)

    def _get_function_data(self):
        """Получение данных о выбранной функции"""
        func_type = self.function_var.get()
        data = FunctionRegistry.get_function_data(func_type)
        if not data:
            raise ValueError(f"Неизвестная функция: {func_type}")
        return data

    def f(self, x):
        """Вычисление значения подынтегральной функции"""
        data = self._get_function_data()
        return data["function"](x)

    def run(self):
        """Запуск расчета интеграла"""
        self.clear_output()
        self.integration_data = []

        method = self.method_key

        try:
            a = safe_float(self.e_a.get())
            b = safe_float(self.e_b.get())
            n = int(self.e_n.get())

            if n <= 0:
                raise ValueError("Количество разбиений n должно быть положительным")

            # Выводим информацию о выбранной функции
            data = self._get_function_data()

            # Вычисление интеграла выбранным методом
            if method == "rect":
                result, self.integration_data = rectangles_method(
                    self.f, a, b, n, self.write
                )
                self.plot(
                    lambda ax: plot_rectangles(
                        self.f, ax, a, b, n, self.integration_data
                    )
                )
            elif method == "trap":
                result, self.integration_data = trapezoidal_method(
                    self.f, a, b, n, self.write
                )
                self.plot(
                    lambda ax: plot_trapezoidal(
                        self.f, ax, a, b, n, self.integration_data
                    )
                )
            elif method == "simpson":
                result, self.integration_data = simpson_method(
                    self.f, a, b, n, self.write
                )
                actual_n = self.integration_data[-1].get("actual_n", n)
                self.plot(
                    lambda ax: plot_simpson(
                        self.f, ax, a, b, actual_n, self.integration_data
                    )
                )
            else:
                self.write("Неизвестный метод")
                return
            self.write("")
            self.write(f"РЕЗУЛЬТАТ: {result:.8f}")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.write(f"Ошибка: {str(e)}")
