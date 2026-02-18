import tkinter as tk
from tkinter import ttk


class TableInput(ttk.Frame):
    """Простейшая табличка ввода значений: m x n Entry.
    Возвращает данные как список списков строк (пустые -> '').
    """

    def __init__(self, parent, rows=3, cols=3):
        super().__init__(parent)
        self.rows = rows
        self.cols = cols
        self._build()

    def _build(self):
        self.entries = []
        for r in range(self.rows):
            row_entries = []
            for c in range(self.cols):
                e = ttk.Entry(self, width=10)
                e.grid(row=r, column=c, padx=2, pady=2)
                row_entries.append(e)
            self.entries.append(row_entries)

    def get(self):
        data = []
        for r in range(self.rows):
            row = []
            for c in range(self.cols):
                row.append(self.entries[r][c].get().strip())
            data.append(row)
        return data

    def set_size(self, rows, cols):
        for widget in self.winfo_children():
            widget.destroy()
        self.rows = rows
        self.cols = cols
        self._build()

    def set_from_matrix(self, mat):
        r = len(mat)
        c = len(mat[0]) if r > 0 else 0
        self.set_size(r, c)
        for i in range(r):
            for j in range(c):
                self.entries[i][j].delete(0, "end")
                self.entries[i][j].insert(0, str(mat[i][j]))
