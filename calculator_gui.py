"""
GUI Calculator using Tkinter (built into Python — no install needed)
---------------------------------------------------------------------
Run with: python calculator_gui.py
"""

import tkinter as tk

WINDOW_BG = "#1e1e2e"
DISPLAY_BG = "#11111b"
DISPLAY_FG = "#ffffff"
BTN_NUM_BG = "#313244"
BTN_OP_BG = "#89b4fa"
BTN_EQ_BG = "#a6e3a1"
BTN_CLR_BG = "#f38ba8"
BTN_FG = "#ffffff"
FONT = ("Segoe UI", 18)


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Python Calculator")
        self.geometry("320x460")
        self.resizable(False, False)
        self.configure(bg=WINDOW_BG)

        self.expression = ""
        self._build_display()
        self._build_buttons()

    def _build_display(self):
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            self,
            textvariable=self.display_var,
            font=("Segoe UI", 28),
            bg=DISPLAY_BG,
            fg=DISPLAY_FG,
            bd=0,
            justify="right",
            state="readonly",
            readonlybackground=DISPLAY_BG,
        )
        display.pack(fill="x", padx=15, pady=20, ipady=20)

    def _build_buttons(self):
        frame = tk.Frame(self, bg=WINDOW_BG)
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        buttons = [
            ("C", 0, 0, BTN_CLR_BG), ("⌫", 0, 1, BTN_CLR_BG), ("%", 0, 2, BTN_OP_BG), ("/", 0, 3, BTN_OP_BG),
            ("7", 1, 0, BTN_NUM_BG), ("8", 1, 1, BTN_NUM_BG), ("9", 1, 2, BTN_NUM_BG), ("*", 1, 3, BTN_OP_BG),
            ("4", 2, 0, BTN_NUM_BG), ("5", 2, 1, BTN_NUM_BG), ("6", 2, 2, BTN_NUM_BG), ("-", 2, 3, BTN_OP_BG),
            ("1", 3, 0, BTN_NUM_BG), ("2", 3, 1, BTN_NUM_BG), ("3", 3, 2, BTN_NUM_BG), ("+", 3, 3, BTN_OP_BG),
            ("0", 4, 0, BTN_NUM_BG), (".", 4, 1, BTN_NUM_BG), ("=", 4, 2, BTN_EQ_BG, 2),
        ]

        for spec in buttons:
            text, row, col = spec[0], spec[1], spec[2]
            bg = spec[3]
            colspan = spec[4] if len(spec) > 4 else 1
            btn = tk.Button(
                frame, text=text, font=FONT, bg=bg, fg=BTN_FG, bd=0,
                activebackground=bg, command=lambda t=text: self.on_press(t)
            )
            btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=4, pady=4)

        for i in range(5):
            frame.rowconfigure(i, weight=1)
        for i in range(4):
            frame.columnconfigure(i, weight=1)

    def on_press(self, key):
        if key == "C":
            self.expression = ""
        elif key == "⌫":
            self.expression = self.expression[:-1]
        elif key == "=":
            try:
                # Only allow safe characters before evaluating
                allowed = set("0123456789.+-*/% ")
                if all(ch in allowed for ch in self.expression):
                    self.expression = str(eval(self.expression))
                else:
                    self.expression = "Error"
            except ZeroDivisionError:
                self.expression = "Error: ÷0"
            except Exception:
                self.expression = "Error"
        else:
            self.expression += key

        self.display_var.set(self.expression if self.expression else "0")


if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
