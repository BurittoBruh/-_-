import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class BaseMethodWindow:
    """Базовый класс для окон методов: отвечает за стандартную структуру.
    Каждое окно — Toplevel с зоной ввода (table), кнопками запуска, зоной вывода текста и графиком.
    Перед выводом в текст/график обязательно вызывается clear_output().
    """

    def __init__(self, parent, title="Method", need_plot=True):
        self.parent = parent
        self.win = tk.Toplevel(parent)
        self.win.title(title)
        self.win.protocol("WM_DELETE_WINDOW", self.win.destroy)
        self.need_plot = need_plot

        self.win.geometry("900x700")
        self._build_common()

    def _build_common(self):
        # Главный контейнер
        self.main = ttk.Frame(self.win, padding=8)
        self.main.pack(fill="both", expand=True)

        # Верхняя панель с контролами
        top = ttk.Frame(self.main)
        top.pack(side="top", fill="x", pady=4)

        self.controls = ttk.Frame(top)
        self.controls.pack(side="left", fill="x", expand=True)

        self.run_frame = ttk.Frame(top)
        self.run_frame.pack(side="right")

        # Текстовая область вывода - РАСШИРЯЕТСЯ ПО ВЕРТИКАЛИ КОГДА ГРАФИКА НЕТ
        text_frame = ttk.Frame(self.main)

        if self.need_plot:
            # Когда есть график - текст занимает фиксированную высоту
            text_frame.pack(fill="x", pady=6)
        else:
            # Когда графика нет - текст расширяется на всё доступное пространство
            text_frame.pack(fill="both", expand=True, pady=6)

        self.out_text = tk.Text(text_frame, height=10, wrap="word")
        self.out_text.pack(side="left", fill="both", expand=True)

        text_scrollbar = ttk.Scrollbar(
            text_frame, orient="vertical", command=self.out_text.yview
        )
        text_scrollbar.pack(side="right", fill="y")
        self.out_text.configure(yscrollcommand=text_scrollbar.set)

        # Область графика
        if self.need_plot:
            plot_frame = ttk.Frame(self.main)
            plot_frame.pack(fill="both", expand=True, pady=6)

            # Создаем фигуру с минимальным размером, но она будет растягиваться
            fig = Figure(figsize=(5, 3), dpi=100)
            self.ax = fig.add_subplot(111)

            # Настраиваем отступы для лучшего отображения при растягивании
            fig.tight_layout(pad=2.0)

            self.canvas = FigureCanvasTkAgg(fig, master=plot_frame)
            self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def clear_output(self):
        self.out_text.delete(1.0, "end")
        if self.need_plot:
            self.ax.clear()
            self.canvas.draw()

    def write(self, text):
        self.out_text.insert("end", text + "\n")
        self.out_text.see("end")

    def plot(self, plot_func):
        """plot_func(ax) -> draws on ax"""
        plot_func(self.ax)
        if self.need_plot:
            self.canvas.figure.tight_layout(pad=2.0)
            self.canvas.draw()
            self._auto_resize_for_plot()

    def _auto_resize_for_plot(self):
        """Автоматически изменяет размер окна для правильного отображения графика"""
        current_width = self.win.winfo_width()
        current_height = self.win.winfo_height()

        x = self.win.winfo_x()
        y = self.win.winfo_y()

        new_width = current_width + 1
        new_height = current_height

        self.win.geometry(f"{new_width}x{new_height}+{x}+{y}")

        self.win.after(
            10, self._restore_original_size, current_width, current_height, x, y
        )

    def _restore_original_size(self, width, height, x, y):
        """Восстанавливает оригинальный размер окна"""
        self.win.geometry(f"{width}x{height}+{x}+{y}")

        self.canvas.figure.tight_layout(pad=2.0)
        self.canvas.draw_idle()
