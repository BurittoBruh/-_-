import tkinter as tk
from tkinter import ttk, messagebox
import math

from base_window import BaseMethodWindow
from math_utils import safe_float
from differential_equations.core import euler_method, runge_kutta_method
from differential_equations.plot import plot_solution_comparison


class EquationRegistry:
    """Реестр дифференциальных уравнений для обеспечения масштабируемости"""

    EQUATIONS = {
        "euler": {
            "name": "Уравнение для метода Эйлера",
            "equation_display": "y' = y - 2x,  y(0) = 1",
            "function": lambda x, y: y - 2 * x,
            "exact_solution": lambda x: 2 * x + 2 - math.exp(x),
            "default_params": {"a": 0.0, "b": 1.0, "y0": 1.0, "h": 0.2},
        },
        "rk4": {
            "name": "Уравнение для метода Рунге-Кутта",
            "equation_display": "y' = y - 2x,  y(0) = 1",
            "function": lambda x, y: y - 2 * x,
            "exact_solution": lambda x: 2 * x + 2 - math.exp(x),
            "default_params": {"a": 0.0, "b": 1.0, "y0": 1.0, "h": 0.2},
        },
    }

    @classmethod
    def get_equation_data(cls, method_key):
        """Получение данных уравнения для конкретного метода"""
        if method_key in cls.EQUATIONS:
            return cls.EQUATIONS[method_key]
        return None


class DifferentialEquationsWindows:
    @staticmethod
    def open_window(parent, method_title, method_key):
        DifferentialEquationsWindow(parent, method_title, method_key)


class DifferentialEquationsWindow(BaseMethodWindow):
    def __init__(self, parent, method_title, method_key):
        super().__init__(
            parent,
            title=f"Обыкновенные дифференциальные уравнения (ОДУ) — {method_title}",
        )
        self.method_key = method_key
        self.iteration_data = []
        self._build_method_ui()

    def _build_method_ui(self):
        # Отображение уравнения
        equation_frame = ttk.Frame(self.controls)
        equation_frame.pack(fill="x", pady=5)

        ttk.Label(
            equation_frame,
            text="Дифференциальное уравнение:",
            font=("Arial", 10, "bold"),
        ).pack(anchor="w")

        # Получаем данные об уравнении для отображения
        equation_data = EquationRegistry.get_equation_data(self.method_key)
        if equation_data and "equation_display" in equation_data:
            equation_text = equation_data["equation_display"]
            equation_label = ttk.Label(
                equation_frame, text=equation_text, font=("Arial", 9)
            )
            equation_label.pack(anchor="w", pady=2)

        # Параметры ввода
        param_frame = ttk.Frame(self.controls)
        param_frame.pack(fill="x", pady=4)

        # Левая колонка
        left_frame = ttk.Frame(param_frame)
        left_frame.grid(row=0, column=0, padx=10, sticky="w")

        ttk.Label(left_frame, text="Начало отрезка a:").grid(
            row=0, column=0, padx=2, sticky="w"
        )
        self.e_a = ttk.Entry(left_frame, width=10)
        self.e_a.grid(row=0, column=1, padx=2)

        ttk.Label(left_frame, text="Конец отрезка b:").grid(
            row=1, column=0, padx=2, sticky="w"
        )
        self.e_b = ttk.Entry(left_frame, width=10)
        self.e_b.grid(row=1, column=1, padx=2)

        ttk.Label(left_frame, text="Начальное условие y0:").grid(
            row=2, column=0, padx=2, sticky="w"
        )
        self.e_y0 = ttk.Entry(left_frame, width=10)
        self.e_y0.grid(row=2, column=1, padx=2)

        # Правая колонка
        right_frame = ttk.Frame(param_frame)
        right_frame.grid(row=0, column=1, padx=10, sticky="w")

        ttk.Label(right_frame, text="Шаг h:").grid(row=0, column=0, padx=2, sticky="w")
        self.e_h = ttk.Entry(right_frame, width=10)
        self.e_h.grid(row=0, column=1, padx=2)

        # Установка начальных значений
        self._update_default_params()

        run_btn = ttk.Button(self.run_frame, text="Решить", command=self.run)
        run_btn.pack()

    def _update_default_params(self):
        """Обновление параметров по умолчанию"""
        equation_data = EquationRegistry.get_equation_data(self.method_key)
        if not equation_data or "default_params" not in equation_data:
            return

        default_params = equation_data["default_params"]

        # Очищаем поля
        self.e_a.delete(0, tk.END)
        self.e_b.delete(0, tk.END)
        self.e_y0.delete(0, tk.END)
        self.e_h.delete(0, tk.END)

        # Устанавливаем значения по умолчанию
        if "a" in default_params:
            self.e_a.insert(0, str(default_params["a"]))
        if "b" in default_params:
            self.e_b.insert(0, str(default_params["b"]))
        if "y0" in default_params:
            self.e_y0.insert(0, str(default_params["y0"]))
        if "h" in default_params:
            self.e_h.insert(0, str(default_params["h"]))

    def _get_equation_data(self):
        """Получение данных о выбранном уравнении"""
        equation_data = EquationRegistry.get_equation_data(self.method_key)
        if not equation_data:
            raise ValueError(f"Неизвестное уравнение для метода: {self.method_key}")
        return equation_data

    def differential_eq(self, x, y):
        """Правая часть дифференциального уравнения"""
        data = self._get_equation_data()
        return data["function"](x, y)

    def exact_solution(self, x):
        """Точное решение уравнения"""
        data = self._get_equation_data()
        return data["exact_solution"](x)

    def run(self):
        """Запуск расчета"""
        self.clear_output()
        self.iteration_data = []

        method = self.method_key

        try:
            a = safe_float(self.e_a.get())
            b = safe_float(self.e_b.get())
            y0 = safe_float(self.e_y0.get())
            h = safe_float(self.e_h.get())

            self._validate_parameters(a, b, y0, h)

            self.write(f"Решение дифференциального уравнения")
            self.write(f"Отрезок: [{a}, {b}]")
            self.write(f"Начальное условие: y({a}) = {y0}")
            self.write(f"Шаг: {h}")
            self.write("")

            if method == "euler":
                self.write("Применяем метод Эйлера:")
                self.write("─" * 50)

                result, self.iteration_data = euler_method(
                    self.differential_eq, a, y0, b, h, self.write
                )

                if result:
                    x_final, y_final = result
                    exact_y = self.exact_solution(x_final)
                    error = abs(y_final - exact_y)

                    self.write("")
                    self.write("Результаты вычислений:")
                    self.write(f"• Численное решение: y({x_final:.4f}) = {y_final:.6f}")
                    self.write(f"• Точное решение:    y({x_final:.4f}) = {exact_y:.6f}")
                    self.write(f"• Абсолютная погрешность: {error:.2e}")

                    self.plot(
                        lambda ax: plot_solution_comparison(
                            [self.iteration_data],
                            ["Метод Эйлера"],
                            self.exact_solution,
                            ax,
                        )
                    )

            elif method == "rk4":
                self.write("Применяем метод Рунге-Кутта 4-го порядка:")
                self.write("─" * 50)

                result, self.iteration_data = runge_kutta_method(
                    self.differential_eq, a, y0, b, h, self.write
                )

                if result:
                    x_final, y_final = result
                    exact_y = self.exact_solution(x_final)
                    error = abs(y_final - exact_y)

                    self.write("")
                    self.write("Результаты вычислений:")
                    self.write(f"• Численное решение: y({x_final:.4f}) = {y_final:.6f}")
                    self.write(f"• Точное решение:    y({x_final:.4f}) = {exact_y:.6f}")
                    self.write(f"• Абсолютная погрешность: {error:.2e}")

                    self.plot(
                        lambda ax: plot_solution_comparison(
                            [self.iteration_data],
                            ["Метод Рунге-Кутта"],
                            self.exact_solution,
                            ax,
                        )
                    )
            else:
                self.write("Неизвестный метод")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.write(f"Ошибка: {str(e)}")

    def _validate_parameters(self, a, b, y0, h):
        """Проверка корректности параметров"""
        if b <= a:
            raise ValueError("Конец отрезка должен быть больше начала")
        if h <= 0:
            raise ValueError("Шаг должен быть положительным")
        if h > (b - a):
            raise ValueError("Шаг слишком большой для заданного отрезка")
