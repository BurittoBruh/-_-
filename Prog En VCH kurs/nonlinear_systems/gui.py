import tkinter as tk
from tkinter import ttk, messagebox
import math

from base_window import BaseMethodWindow
from math_utils import safe_float
from nonlinear_systems.core import (
    check_simple_iteration_conditions,
    check_newton_system_conditions,
    simple_iteration_system,
    newton_system,
)
from nonlinear_systems.plot import plot_simple_iteration_system, plot_newton_system


class SystemRegistry:
    """Реестр систем уравнений для обеспечения масштабируемости"""

    SYSTEMS = {
        "simple_iter": {
            "name": "Система для метода простых итераций",
            "system_display": "cos(x-1) + y = 0.5\nx - cos(y) = 3",
            "functions": {
                "f1": lambda x, y: math.cos(x - 1) + y - 0.5,
                "f2": lambda x, y: x - math.cos(y) - 3,
            },
            "phi_functions": {
                "phi1": lambda x, y: math.cos(y) + 3,
                "phi2": lambda x, y: 0.5 - math.cos(x - 1),
            },
            "default_params": {"x0": 1.0, "y0": 1.0},
            "plot_range": lambda x0, y0: (x0 - 2, x0 + 2, y0 - 2, y0 + 2),
        },
        "newton": {
            "name": "Система для метода Ньютона",
            "system_display": "sin(x+y) - 1.2x = 0.2\nx^2 + y^2 = 1, x>0, y>0",
            "functions": {
                "f1": lambda x, y: math.sin(x + y) - 1.2 * x - 0.2,
                "f2": lambda x, y: x**2 + y**2 - 1,
            },
            "jacobian": {
                "df1_dx": lambda x, y: math.cos(x + y) - 1.2,
                "df1_dy": lambda x, y: math.cos(x + y),
                "df2_dx": lambda x, y: 2 * x,
                "df2_dy": lambda x, y: 2 * y,
            },
            "default_params": {"x0": 0.8, "y0": 0.6},
            "plot_range": lambda x0, y0: (0.1, 1.5, 0.1, 1.5),
        },
    }

    @classmethod
    def get_system_data(cls, method_key):
        """Получение данных системы для конкретного метода"""
        if method_key == "simple_iter":
            return cls.SYSTEMS["simple_iter"]
        elif method_key == "newton":
            return cls.SYSTEMS["newton"]
        return None


class NonlinearSystemsWindows:
    @staticmethod
    def open_window(parent, method_title, method_key):
        NonlinearSystemsWindow(parent, method_title, method_key)


class NonlinearSystemsWindow(BaseMethodWindow):
    def __init__(self, parent, method_title, method_key):
        super().__init__(
            parent, title=f"Системы нелинейных уравнений (СНУ) — {method_title}"
        )
        self.method_key = method_key
        self.iteration_data = []
        self._build_method_ui()

    def _build_method_ui(self):
        # Отображение системы уравнений
        system_frame = ttk.Frame(self.controls)
        system_frame.pack(fill="x", pady=5)

        ttk.Label(
            system_frame, text="Система уравнений:", font=("Arial", 10, "bold")
        ).pack(anchor="w")

        # Получаем данные о системе для отображения
        system_data = SystemRegistry.get_system_data(self.method_key)
        if system_data and "system_display" in system_data:
            system_text = system_data["system_display"]
            system_label = ttk.Label(system_frame, text=system_text, font=("Arial", 9))
            system_label.pack(anchor="w", pady=2)

        # Параметры ввода
        param_frame = ttk.Frame(self.controls)
        param_frame.pack(fill="x", pady=4)

        ttk.Label(param_frame, text="Начальное приближение x0:").grid(
            row=0, column=0, padx=2, sticky="w"
        )
        self.e_x0 = ttk.Entry(param_frame, width=12)
        self.e_x0.grid(row=0, column=1, padx=2)

        ttk.Label(param_frame, text="Начальное приближение y0:").grid(
            row=1, column=0, padx=2, sticky="w"
        )
        self.e_y0 = ttk.Entry(param_frame, width=12)
        self.e_y0.grid(row=1, column=1, padx=2)

        ttk.Label(param_frame, text="Точность:").grid(
            row=2, column=0, padx=2, sticky="w"
        )
        self.e_tol = ttk.Entry(param_frame, width=12)
        self.e_tol.grid(row=2, column=1, padx=2)
        self.e_tol.insert(0, "0.001")

        # Установка начальных значений
        self._update_default_params()

        run_btn = ttk.Button(self.run_frame, text="Запустить", command=self.run)
        run_btn.pack()

    def _update_default_params(self):
        """Обновление параметров по умолчанию"""
        system_data = SystemRegistry.get_system_data(self.method_key)
        if not system_data or "default_params" not in system_data:
            return

        default_params = system_data["default_params"]

        # Очищаем поля
        self.e_x0.delete(0, tk.END)
        self.e_y0.delete(0, tk.END)

        # Устанавливаем значения по умолчанию
        if "x0" in default_params:
            self.e_x0.insert(0, str(default_params["x0"]))
        if "y0" in default_params:
            self.e_y0.insert(0, str(default_params["y0"]))

    def _get_system_data(self):
        """Получение данных о выбранной системе"""
        system_data = SystemRegistry.get_system_data(self.method_key)
        if not system_data:
            raise ValueError(f"Неизвестная система для метода: {self.method_key}")
        return system_data

    def _get_plot_range(self, x0, y0):
        """Получение диапазона для построения графика"""
        data = self._get_system_data()
        return data["plot_range"](x0, y0)

    def f1(self, x, y):
        """Вычисление значения первой функции системы"""
        data = self._get_system_data()
        return data["functions"]["f1"](x, y)

    def f2(self, x, y):
        """Вычисление значения второй функции системы"""
        data = self._get_system_data()
        return data["functions"]["f2"](x, y)

    def phi1(self, x, y):
        """Вычисление значения первой функции итерационного процесса"""
        data = self._get_system_data()
        return data["phi_functions"]["phi1"](x, y)

    def phi2(self, x, y):
        """Вычисление значения второй функции итерационного процесса"""
        data = self._get_system_data()
        return data["phi_functions"]["phi2"](x, y)

    def jacobian(self, x, y):
        """Вычисление якобиана системы"""
        data = self._get_system_data()
        jac = data["jacobian"]
        return [
            [jac["df1_dx"](x, y), jac["df1_dy"](x, y)],
            [jac["df2_dx"](x, y), jac["df2_dy"](x, y)],
        ]

    def run(self):
        """Запуск расчета"""
        self.clear_output()
        self.iteration_data = []

        method = self.method_key

        try:
            x0 = safe_float(self.e_x0.get())
            y0 = safe_float(self.e_y0.get())
            tol = safe_float(self.e_tol.get(), 1e-3)

            self.write(f"Начальное приближение: x0 = {x0:.6f}, y0 = {y0:.6f}")
            self.write(f"Точность: {tol}")
            self.write("")

            if method == "simple_iter":
                if check_simple_iteration_conditions(
                    self.phi1, self.phi2, x0, y0, self.write
                ):
                    result, self.iteration_data = simple_iteration_system(
                        self.phi1, self.phi2, self.f1, self.f2, x0, y0, tol, self.write
                    )
                    if result:
                        x_root, y_root = result
                        self.plot(
                            lambda ax: plot_simple_iteration_system(
                                self.f1,
                                self.f2,
                                ax,
                                x0,
                                y0,
                                x_root,
                                y_root,
                                self.iteration_data,
                            )
                        )

            elif method == "newton":
                if check_newton_system_conditions(
                    self.f1, self.f2, self.jacobian, x0, y0, self.write
                ):
                    result, self.iteration_data = newton_system(
                        self.f1, self.f2, self.jacobian, x0, y0, tol, self.write
                    )
                    if result:
                        x_root, y_root = result
                        self.plot(
                            lambda ax: plot_newton_system(
                                self.f1,
                                self.f2,
                                ax,
                                x0,
                                y0,
                                x_root,
                                y_root,
                                self.iteration_data,
                            )
                        )
            else:
                self.write("Неизвестный метод")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.write(f"Ошибка: {str(e)}")
