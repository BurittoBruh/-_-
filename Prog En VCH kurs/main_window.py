import tkinter as tk
from tkinter import ttk

from base_window import BaseMethodWindow
from nonlinear_equations.gui import NonlinearEquationsWindows
from linear_systems.gui import LinearSystemsWindows
from nonlinear_systems.gui import NonlinearSystemsWindows
from differential_equations.gui import DifferentialEquationsWindows
from numerical_integration.gui import NumericalIntegrationWindows
from numerical_differentiation.gui import NumericalDifferentiationWindows
from function_interpolation.gui import FunctionInterpolationWindows


LEFT_SECTIONS = [
    (
        "Нелинейные уравнения (НУ)",
        NonlinearEquationsWindows,
        [
            (
                "Половинного деления",
                "методом половинного деления (бисекций)",
                "bisection",
            ),
            ("Хорд", "методом хорд", "secant"),
            ("Ньютона", "методом Ньютона", "newton"),
        ],
    ),
    (
        "Системы линейных алгебраических уравнений (СЛАУ)",
        LinearSystemsWindows,
        [
            ("Гаусса", "методом Гаусса", "gauss"),
            (
                "Итераций",
                "методом итераций (метод последовательных приближений)",
                "jacobi",
            ),
            ("Зейделя", "методом Зейделя", "gauss_seidel"),
        ],
    ),
    (
        "Системы нелинейных уравнений (СНУ)",
        NonlinearSystemsWindows,
        [
            ("Простых итераций", "методом простых итераций", "simple_iter"),
            ("Ньютона", "методом Ньютона", "newton"),
        ],
    ),
    (
        "Обыкновенные дифференциальные уравнения (ОДУ)",
        DifferentialEquationsWindows,
        [
            ("Эйлера", "методом Эйлера", "euler"),
            ("Рунге-Кутта", "методом Рунге-Кутта", "rk4"),
        ],
    ),
]

RIGHT_SECTIONS = [
    (
        "Численное интегрирование",
        NumericalIntegrationWindows,
        [
            ("Прямоугольников", "методом прямоугольников", "rect"),
            ("Трапеций", "методом трапеций", "trap"),
            ("Симпсона", "методом Симпсона", "simpson"),
        ],
    ),
    (
        "Численное дифференцирование",
        NumericalDifferentiationWindows,
        [
            (
                "Интерполяционный полином Ньютона",
                "используя интерполяционный полином Ньютона",
                "newton_poly",
            )
        ],
    ),
    (
        "Интерполяция функций",
        FunctionInterpolationWindows,
        [
            ("Лагранжа", "методом Лагранжа", "lagrange"),
            ("Ньютона", "методом Ньютона", "newton"),
            ("Кубический сплайн", "кубическим сплайном", "spline"),
        ],
    ),
]


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("ППП «Вычислительная математика»")
        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.root, padding=12)
        frame.pack(fill="both", expand=True)

        # Создание левой колонки
        left_frame = ttk.Frame(frame)
        left_frame.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")

        # Создание правой колонки
        right_frame = ttk.Frame(frame)
        right_frame.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")

        # Заполнение левой колонки
        for i, (title, cls, buttons) in enumerate(LEFT_SECTIONS):
            sec_frame = ttk.LabelFrame(left_frame, text=title, padding=8)
            sec_frame.pack(fill="x", padx=4, pady=6, expand=True)

            for bt_text, method_title, method_key in buttons:
                btn = ttk.Button(
                    sec_frame,
                    text=bt_text,
                    command=lambda cls=cls, method_title=method_title, method_key=method_key: cls.open_window(
                        self.root, method_title, method_key
                    ),
                )
                btn.pack(side="top", fill="x", padx=4, pady=2)

        # Заполнение правой колонки
        for i, (title, cls, buttons) in enumerate(RIGHT_SECTIONS):
            sec_frame = ttk.LabelFrame(right_frame, text=title, padding=8)
            sec_frame.pack(fill="x", padx=4, pady=6, expand=True)

            for bt_text, method_title, method_key in buttons:
                btn = ttk.Button(
                    sec_frame,
                    text=bt_text,
                    command=lambda cls=cls, method_title=method_title, method_key=method_key: cls.open_window(
                        self.root, method_title, method_key
                    ),
                )
                btn.pack(side="top", fill="x", padx=4, pady=2)

        # Настройка grid
        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(0, weight=1)

        left_frame.columnconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)
