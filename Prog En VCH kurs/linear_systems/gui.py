import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

from base_window import BaseMethodWindow
from table_widget import TableInput
from linear_systems.core import (
    format_equation,
    gaussian_elimination_with_steps,
    jacobi_with_steps,
    gauss_seidel_with_steps,
    check_solution,
)
from math_utils import safe_float


class LinearSystemsWindows:
    @staticmethod
    def open_window(parent, method_title, method_key):
        LinearSystemsWindow(parent, method_title, method_key)


class LinearSystemsWindow(BaseMethodWindow):
    def __init__(self, parent, method_title, method_key):
        super().__init__(
            parent,
            title=f"Системы линейных алгебраических уравнений (СЛАУ) — {method_title}",
            need_plot=False,
        )
        self.method_key = method_key
        self.iteration_data = []
        self._build_ui()

    def _build_ui(self):
        variant_frame = ttk.Frame(self.controls)
        variant_frame.pack(fill="x", pady=5)

        ttk.Label(variant_frame, text="Выберите вариант:").pack(anchor="w")

        self.variant_var = tk.StringVar(value="variant1")
        self.variant_var.trace("w", self._on_variant_change)

        variants_frame = ttk.Frame(variant_frame)
        variants_frame.pack(fill="x", pady=2)

        ttk.Radiobutton(
            variants_frame,
            text="Вариант 1",
            variable=self.variant_var,
            value="variant1",
        ).pack(anchor="w")
        ttk.Radiobutton(
            variants_frame,
            text="Вариант 2",
            variable=self.variant_var,
            value="variant2",
        ).pack(anchor="w")

        # Параметры ввода для итерационных методов
        if self.method_key in ["jacobi", "gauss_seidel"]:
            param_frame = ttk.Frame(self.controls)
            param_frame.pack(fill="x", pady=4)

            ttk.Label(param_frame, text="Точность:").grid(row=0, column=0, padx=2)
            self.e_tol = ttk.Entry(param_frame, width=12)
            self.e_tol.grid(row=0, column=1, padx=2)
            self.e_tol.insert(0, "0.001")

            ttk.Label(param_frame, text="Макс. итераций:").grid(row=0, column=2, padx=2)
            self.e_max_iter = ttk.Entry(param_frame, width=12)
            self.e_max_iter.grid(row=0, column=3, padx=2)
            self.e_max_iter.insert(0, "100")

        # matrix size controls
        controls = ttk.Frame(self.controls)
        controls.pack(pady=5)
        ttk.Label(controls, text="n:").grid(row=0, column=0)
        self.e_n = ttk.Entry(controls, width=5)
        self.e_n.grid(row=0, column=1)
        self.e_n.insert(0, "3")
        btn_size = ttk.Button(
            controls, text="Создать таблицу", command=self.create_table
        )
        btn_size.grid(row=0, column=2, padx=4)

        self.table = TableInput(
            self.controls, rows=3, cols=4
        )  # augmented matrix 3x4 default
        self.table.pack(pady=5)

        run_btn = ttk.Button(self.run_frame, text="Решить", command=self.run)
        run_btn.pack()

        # preload variant №1 as default
        self._load_variant1()

    def _on_variant_change(self, *args):
        """Обработчик изменения варианта"""
        variant = self.variant_var.get()
        if variant == "variant1":
            self._load_variant1()
        else:
            self._load_variant2()

    def _load_variant1(self):
        """Загрузка варианта 1"""
        mat = [
            ["7.09", "1.17", "-2.23", "-4.75"],
            ["0.43", "1.4", "-0.622", "-1.05"],
            ["3.21", "-4.25", "2.13", "-5.06"],
        ]
        self.table.set_from_matrix(mat)
        self.e_n.delete(0, tk.END)
        self.e_n.insert(0, "3")

    def _load_variant2(self):
        """Загрузка варианта 2"""
        mat = [
            ["0.12", "-1.0", "0.32", "0.18", "0.72"],
            ["0.08", "0.12", "0.77", "0.32", "0.58"],
            ["0.25", "0.02", "0.14", "-1.0", "-1.56"],
            ["-0.77", "-0.14", "0.06", "-0.12", "-1.21"],
        ]
        self.table.set_from_matrix(mat)
        self.e_n.delete(0, tk.END)
        self.e_n.insert(0, "4")

    def _display_system(self, data):
        """Отображение системы уравнений в красивом виде"""
        n = len(data)
        var_names = ["x1", "x2", "x3", "x4", "x5", "x6"][:n]

        self.write("Система уравнений:")
        self.write("{ " + format_equation(data[0], var_names))
        for i in range(1, n - 1):
            self.write("{ " + format_equation(data[i], var_names))
        if n > 1:
            self.write("{ " + format_equation(data[n - 1], var_names))
        self.write("")

    def create_table(self):
        n = int(self.e_n.get() or 3)
        self.table.set_size(n, n + 1)

    def run(self):
        self.clear_output()
        self.iteration_data = []

        data = self.table.get()
        n = len(data)

        self._display_system(data)

        a = []
        b = []
        for r in data:
            row = [safe_float(val, 0.0) for val in r[:-1]]
            a.append(row)
            b.append(safe_float(r[-1], 0.0))

        try:
            if self.method_key == "gauss":
                x = gaussian_elimination_with_steps(a, b, self.write)

                self.write("\nРЕЗУЛЬТАТ:")
                for i, xi in enumerate(x, 1):
                    self.write(f"x_{i} = {xi:.8f}")

                check_solution(a, b, x, self.write)

            elif self.method_key == "jacobi":
                tol = safe_float(self.e_tol.get(), 1e-3)
                max_iter = int(safe_float(self.e_max_iter.get(), 100))

                x, iterations = jacobi_with_steps(a, b, tol, max_iter, self.write)

                self.write("\nРЕЗУЛЬТАТ:")
                for i, xi in enumerate(x, 1):
                    rounded_xi = round(xi, -int(np.log10(tol)))
                    self.write(f"x_{i} = {rounded_xi}")
                self.write(f"Итераций: {iterations}")

                check_solution(a, b, x, self.write)

            elif self.method_key == "gauss_seidel":
                tol = safe_float(self.e_tol.get(), 1e-3)
                max_iter = int(safe_float(self.e_max_iter.get(), 100))

                x, iterations = gauss_seidel_with_steps(a, b, tol, max_iter, self.write)

                self.write("\nРЕЗУЛЬТАТ:")
                for i, xi in enumerate(x, 1):
                    rounded_xi = round(xi, -int(np.log10(tol)))
                    self.write(f"x_{i} = {rounded_xi}")
                self.write(f"Итераций: {iterations}")

                check_solution(a, b, x, self.write)

            else:
                self.write("Неизвестный метод.")

        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.write(f"Ошибка: {str(e)}")
