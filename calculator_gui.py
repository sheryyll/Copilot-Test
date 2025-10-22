import tkinter as tk
from tkinter import ttk

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced Calculator")
        self.root.geometry("320x460")  # 💡 Increased size
        self.root.configure(bg="#f7f7f7")

        # 🧾 Calculation history
        self.history = tk.Text(root, height=4, font=('Helvetica', 10), state='disabled',
                               bg="#eeeeee", relief='flat', wrap='word')
        self.history.grid(row=0, column=0, columnspan=4, pady=(10, 5), padx=10, sticky='ew')

        # 🧮 Entry field
        self.entry = ttk.Entry(root, font=('Helvetica', 16), justify='right')
        self.entry.grid(row=1, column=0, columnspan=4, pady=8, padx=10, sticky='ew')

        # ✨ Custom button style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            'TButton',
            font=('Helvetica', 13, 'bold'),
            padding=8,
            background='#ffffff',
            relief='flat'
        )
        style.map(
            'TButton',
            background=[('active', '#d9d9d9')],
            relief=[('pressed', 'sunken')]
        )

        self.create_buttons()

        # ⌨️ Keyboard bindings
        self.root.bind('<Key>', self.on_key_press)
        self.root.bind('<Return>', lambda e: self.on_button_click('='))
        self.root.bind('<BackSpace>', lambda e: self.on_button_click('⌫'))

    def create_buttons(self):
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '⌫', '+',
            'C', '='
        ]

        row_val = 2
        col_val = 0

        for button in buttons:
            action = lambda x=button: self.on_button_click(x)
            b = ttk.Button(self.root, text=button, command=action)
            b.grid(row=row_val, column=col_val, padx=6, pady=6, ipadx=10, ipady=10, sticky='nsew')

            # Make each cell expand evenly
            self.root.grid_rowconfigure(row_val, weight=1)
            self.root.grid_columnconfigure(col_val, weight=1)

            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

    def on_button_click(self, char):
        if char == 'C':
            self.entry.delete(0, tk.END)
        elif char == '⌫':
            current_text = self.entry.get()
            if current_text:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, current_text[:-1])
        elif char == '=':
            expr = self.entry.get()
            try:
                if not expr or not self.is_valid_expression(expr):
                    raise ValueError("Invalid")
                result = eval(expr, {"__builtins__": None}, {})
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
                self.add_to_history(expr, result)
            except ZeroDivisionError:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Div by 0")
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
        else:
            current_text = self.entry.get()
            if char == '.' and self._last_number_has_decimal(current_text):
                return
            new_text = current_text + char
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, new_text)

    def on_key_press(self, event):
        char = event.char
        if char in '0123456789+-*/.':
            self.on_button_click(char)
        elif event.keysym == 'Return':
            self.on_button_click('=')
        elif event.keysym == 'BackSpace':
            self.on_button_click('⌫')
        elif event.keysym.upper() == 'C':
            self.on_button_click('C')

    def add_to_history(self, expr, result):
        self.history.config(state='normal')
        self.history.insert(tk.END, f"{expr} = {result}\n")
        self.history.see(tk.END)
        self.history.config(state='disabled')

    def is_valid_expression(self, expr):
        import re
        return re.fullmatch(r'[\d\.\+\-\*/ ]+', expr) is not None

    def _last_number_has_decimal(self, text):
        import re
        numbers = re.findall(r'(\d*\.?\d*)', text)
        if numbers:
            last = numbers[-2] if len(numbers) > 1 else numbers[-1]
            return '.' in last
        return False


if __name__ == "__main__":
    root = tk.Tk()
    calculator = CalculatorGUI(root)
    root.mainloop()
