import tkinter as tk
from tkinter import font
import math


COLOR_FONDO = "#0d0d1a"
COLOR_DISPLAY_BG = "#15152a"
COLOR_DISPLAY_TXT = "#ffffff"
COLOR_NUM = "#1e1e3a"
COLOR_NUM_TXT = "#c8d6e5"
COLOR_OP = "#ff6b35"
COLOR_OP_TXT = "#ffffff"
COLOR_IGUAL = "#ff4757"
COLOR_IGUAL_TXT = "#ffffff"
COLOR_SPECIAL = "#2d2d4a"
COLOR_SPECIAL_TXT = "#54a0ff"
COLOR_MEM = "#1a1a3a"
COLOR_MEM_TXT = "#ff9ff3"
COLOR_BORRAR = "#ff4757"
COLOR_BORRAR_TXT = "#ffffff"
COLOR_HIST = "#4a4a6a"
COLOR_ACTIVE = "#3d3d6a"


class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Pro JAIDER::::)")
        self.root.resizable(False, False)
        self.root.configure(bg=COLOR_FONDO)

        self.expression = ""
        self.resultado = tk.StringVar()
        self.resultado.set("0")
        self.memoria = 0
        self.historial = []

        self._crear_widgets()
        self._bind_teclado()

    def _crear_widgets(self):
        fuente_display = font.Font(family="Segoe UI", size=28, weight="bold")
        fuente_btn = font.Font(family="Segoe UI", size=14, weight="bold")

        entrada = tk.Entry(
            self.root,
            textvariable=self.resultado,
            font=fuente_display,
            justify="right",
            state="readonly",
            readonlybackground=COLOR_DISPLAY_BG,
            fg=COLOR_DISPLAY_TXT,
            bd=0,
            highlightthickness=0,
        )
        entrada.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=(15, 5), ipady=15)

        self.historial_label = tk.Label(
            self.root,
            text="",
            font=font.Font(family="Segoe UI", size=10),
            bg=COLOR_FONDO,
            fg=COLOR_HIST,
            anchor="e",
        )
        self.historial_label.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=10)

        botones = [
            ("MC", 2, 0, COLOR_MEM, COLOR_MEM_TXT, "mem_clear"),
            ("MR", 2, 1, COLOR_MEM, COLOR_MEM_TXT, "mem_recall"),
            ("M+", 2, 2, COLOR_MEM, COLOR_MEM_TXT, "mem_add"),
            ("M-", 2, 3, COLOR_MEM, COLOR_MEM_TXT, "mem_sub"),
            ("(", 3, 0, COLOR_SPECIAL, COLOR_SPECIAL_TXT, None),
            (")", 3, 1, COLOR_SPECIAL, COLOR_SPECIAL_TXT, None),
            ("⌫", 3, 2, COLOR_BORRAR, COLOR_BORRAR_TXT, "backspace"),
            ("C", 3, 3, COLOR_BORRAR, COLOR_BORRAR_TXT, "clear"),
            ("7", 4, 0, COLOR_NUM, COLOR_NUM_TXT, None),
            ("8", 4, 1, COLOR_NUM, COLOR_NUM_TXT, None),
            ("9", 4, 2, COLOR_NUM, COLOR_NUM_TXT, None),
            ("/", 4, 3, COLOR_OP, COLOR_OP_TXT, None),
            ("4", 5, 0, COLOR_NUM, COLOR_NUM_TXT, None),
            ("5", 5, 1, COLOR_NUM, COLOR_NUM_TXT, None),
            ("6", 5, 2, COLOR_NUM, COLOR_NUM_TXT, None),
            ("*", 5, 3, COLOR_OP, COLOR_OP_TXT, None),
            ("1", 6, 0, COLOR_NUM, COLOR_NUM_TXT, None),
            ("2", 6, 1, COLOR_NUM, COLOR_NUM_TXT, None),
            ("3", 6, 2, COLOR_NUM, COLOR_NUM_TXT, None),
            ("-", 6, 3, COLOR_OP, COLOR_OP_TXT, None),
            ("±", 7, 0, COLOR_NUM, COLOR_NUM_TXT, "negate"),
            ("0", 7, 1, COLOR_NUM, COLOR_NUM_TXT, None),
            (".", 7, 2, COLOR_NUM, COLOR_NUM_TXT, None),
            ("+", 7, 3, COLOR_OP, COLOR_OP_TXT, None),
            ("√", 8, 0, COLOR_SPECIAL, COLOR_SPECIAL_TXT, "sqrt"),
            ("x²", 8, 1, COLOR_SPECIAL, COLOR_SPECIAL_TXT, "square"),
            ("%", 8, 2, COLOR_SPECIAL, COLOR_SPECIAL_TXT, "percent"),
            ("=", 8, 3, COLOR_IGUAL, COLOR_IGUAL_TXT, "calcular"),
        ]

        for args in botones:
            texto, fila, col, bg, fg, comando = args
            btn = tk.Button(
                self.root,
                text=texto,
                font=fuente_btn,
                bg=bg,
                fg=fg,
                bd=0,
                activebackground=COLOR_ACTIVE,
                activeforeground="#ffffff",
                cursor="hand2",
                command=lambda t=texto, c=comando: self._clic(t, c),
            )
            btn.grid(row=fila, column=col, sticky="nsew", padx=3, pady=3, ipady=8)

        for i in range(4):
            self.root.columnconfigure(i, weight=1, minsize=85)
        for i in range(9):
            self.root.rowconfigure(i, weight=1)

    def _bind_teclado(self):
        self.root.bind("<Key>", self._tecla)
        self.root.bind("<Return>", lambda e: self._clic("=", "calcular"))
        self.root.bind("<BackSpace>", lambda e: self._clic("⌫", "backspace"))
        self.root.bind("<Escape>", lambda e: self._clic("C", "clear"))

    def _tecla(self, event):
        tecla = event.char
        if tecla in "0123456789.+-*/()":
            self._clic(tecla, None)
        elif tecla == "%":
            self._clic("%", "percent")

    def _clic(self, valor, comando):
        if comando == "clear":
            self.expression = ""
            self.resultado.set("0")
            return

        if comando == "backspace":
            self.expression = self.expression[:-1]
            self.resultado.set(self.expression if self.expression else "0")
            return

        if comando == "negate":
            if self.expression and self.expression[0] == "-":
                self.expression = self.expression[1:]
            elif self.expression:
                self.expression = "-" + self.expression
            else:
                self.expression = "-"
            self.resultado.set(self.expression)
            return

        if comando == "sqrt":
            try:
                num = float(self.expression) if self.expression else 0
                res = math.sqrt(num)
                self._agregar_historial(f"√({self.expression}) = {res}")
                self.resultado.set(str(res))
                self.expression = str(res)
            except Exception:
                self.resultado.set("Error")
                self.expression = ""
            return

        if comando == "square":
            try:
                num = float(self.expression) if self.expression else 0
                res = num ** 2
                self._agregar_historial(f"({num})² = {res}")
                self.resultado.set(str(res))
                self.expression = str(res)
            except Exception:
                self.resultado.set("Error")
                self.expression = ""
            return

        if comando == "percent":
            try:
                num = float(self.expression) if self.expression else 0
                res = num / 100
                self.resultado.set(str(res))
                self.expression = str(res)
            except Exception:
                self.resultado.set("Error")
                self.expression = ""
            return

        if comando == "mem_clear":
            self.memoria = 0
            return

        if comando == "mem_recall":
            self.expression = str(self.memoria)
            self.resultado.set(self.expression)
            return

        if comando == "mem_add":
            try:
                self.memoria += float(self.expression) if self.expression else 0
            except Exception:
                pass
            return

        if comando == "mem_sub":
            try:
                self.memoria -= float(self.expression) if self.expression else 0
            except Exception:
                pass
            return

        if comando == "calcular":
            self._calcular()
            return

        if valor in ("+", "-", "*", "/") and self.expression == "":
            return

        self.expression += valor
        self.resultado.set(self.expression)

    def _calcular(self):
        try:
            expr = self.expression
            resultado = eval(expr)
            self._agregar_historial(f"{expr} = {resultado}")
            self.resultado.set(str(resultado))
            self.expression = str(resultado)
        except Exception:
            self.resultado.set("Error")
            self.expression = ""

    def _agregar_historial(self, texto):
        self.historial.append(texto)
        ultimos = self.historial[-3:]
        self.historial_label.config(text=" | ".join(ultimos))


def main():
    root = tk.Tk()
    Calculadora(root)
    root.mainloop()


if __name__ == "__main__":
    main()
