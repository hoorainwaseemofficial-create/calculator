import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math


class Calculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Colorful Calculator - by Hoorain Waseem")
        self.root.geometry("500x700")
        self.root.configure(bg='#2C3E50')
        self.root.resizable(False, False)

        # Variables
        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.history = []

        # Create UI
        self.create_widgets()

    def create_widgets(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg='#34495E', height=60)
        header_frame.pack(fill='x', padx=10, pady=(10, 5))
        header_frame.pack_propagate(False)

        # Header Label
        header_label = tk.Label(
            header_frame,
            text="Product developed by: Hoorain Waseem",
            font=('Arial', 12, 'bold'),
            bg='#34495E',
            fg='#ECF0F1'
        )
        header_label.pack(expand=True)

        # Display Frame
        display_frame = tk.Frame(self.root, bg='#2C3E50')
        display_frame.pack(fill='x', padx=10, pady=5)

        # Display Entry
        self.display_var = tk.StringVar(value="0")
        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=('Arial', 20, 'bold'),
            bg='#ECF0F1',
            fg='#2C3E50',
            bd=0,
            relief='flat',
            justify='right',
            state='readonly'
        )
        self.display.pack(fill='x', ipady=15)

        # History Button
        history_btn = tk.Button(
            display_frame,
            text="History",
            font=('Arial', 10, 'bold'),
            bg='#9B59B6',
            fg='white',
            bd=0,
            relief='flat',
            command=self.show_history,
            cursor='hand2'
        )
        history_btn.pack(pady=(5, 0), anchor='e')

        # Main Calculator Frame
        calc_frame = tk.Frame(self.root, bg='#2C3E50')
        calc_frame.pack(fill='both', expand=True, padx=10, pady=5)

        # Button configurations
        button_config = {
            'font': ('Arial', 14, 'bold'),
            'bd': 0,
            'relief': 'flat',
            'cursor': 'hand2'
        }

        # Row 0 - Special functions
        buttons_row0 = [
            ('C', '#E74C3C', self.clear_all),
            ('CE', '#E67E22', self.clear_entry),
            ('⌫', '#F39C12', self.backspace),
            ('π', '#3498DB', lambda: self.insert_pi())
        ]

        for i, (text, color, command) in enumerate(buttons_row0):
            btn = tk.Button(
                calc_frame, text=text, bg=color, fg='white',
                command=command, **button_config
            )
            btn.grid(row=0, column=i, sticky='nsew', padx=2, pady=2)

        # Row 1
        buttons_row1 = [
            ('7', '#34495E', lambda: self.insert_number('7')),
            ('8', '#34495E', lambda: self.insert_number('8')),
            ('9', '#34495E', lambda: self.insert_number('9')),
            ('÷', '#8E44AD', lambda: self.set_operation('/'))
        ]

        for i, (text, color, command) in enumerate(buttons_row1):
            btn = tk.Button(
                calc_frame, text=text, bg=color, fg='white',
                command=command, **button_config
            )
            btn.grid(row=1, column=i, sticky='nsew', padx=2, pady=2)

        # Row 2
        buttons_row2 = [
            ('4', '#34495E', lambda: self.insert_number('4')),
            ('5', '#34495E', lambda: self.insert_number('5')),
            ('6', '#34495E', lambda: self.insert_number('6')),
            ('×', '#8E44AD', lambda: self.set_operation('*'))
        ]

        for i, (text, color, command) in enumerate(buttons_row2):
            btn = tk.Button(
                calc_frame, text=text, bg=color, fg='white',
                command=command, **button_config
            )
            btn.grid(row=2, column=i, sticky='nsew', padx=2, pady=2)

        # Row 3
        buttons_row3 = [
            ('1', '#34495E', lambda: self.insert_number('1')),
            ('2', '#34495E', lambda: self.insert_number('2')),
            ('3', '#34495E', lambda: self.insert_number('3')),
            ('-', '#8E44AD', lambda: self.set_operation('-'))
        ]

        for i, (text, color, command) in enumerate(buttons_row3):
            btn = tk.Button(
                calc_frame, text=text, bg=color, fg='white',
                command=command, **button_config
            )
            btn.grid(row=3, column=i, sticky='nsew', padx=2, pady=2)

        # Row 4
        buttons_row4 = [
            ('0', '#34495E', lambda: self.insert_number('0')),
            ('.', '#34495E', self.insert_decimal),
            ('%', '#16A085', lambda: self.set_operation('%')),
            ('+', '#8E44AD', lambda: self.set_operation('+'))
        ]

        for i, (text, color, command) in enumerate(buttons_row4):
            btn = tk.Button(
                calc_frame, text=text, bg=color, fg='white',
                command=command, **button_config
            )
            btn.grid(row=4, column=i, sticky='nsew', padx=2, pady=2)

        # Row 5 - Equals button
        equals_btn = tk.Button(
            calc_frame, text='=', bg='#27AE60', fg='white',
            command=self.calculate, **button_config
        )
        equals_btn.grid(row=5, column=0, columnspan=4, sticky='nsew', padx=2, pady=2)

        # Configure grid weights
        for i in range(6):
            calc_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            calc_frame.grid_columnconfigure(i, weight=1)

    def insert_number(self, number):
        if self.current == "0" or self.current == "Error":
            self.current = number
        else:
            self.current += number
        self.update_display()

    def insert_decimal(self):
        if "." not in self.current and self.current != "Error":
            if self.current == "0":
                self.current = "0."
            else:
                self.current += "."
        self.update_display()

    def insert_pi(self):
        if self.current == "0" or self.current == "Error":
            self.current = str(math.pi)
        else:
            self.current += str(math.pi)
        self.update_display()

    def set_operation(self, op):
        if self.previous and self.operation and self.current != "Error":
            self.calculate()

        self.previous = self.current
        self.operation = op
        self.current = "0"

    def calculate(self):
        if not self.previous or not self.operation:
            return

        try:
            prev_num = float(self.previous)
            curr_num = float(self.current)

            if self.operation == '+':
                result = prev_num + curr_num
            elif self.operation == '-':
                result = prev_num - curr_num
            elif self.operation == '*':
                result = prev_num * curr_num
            elif self.operation == '/':
                if curr_num == 0:
                    self.current = "Error"
                    self.update_display()
                    return
                result = prev_num / curr_num
            elif self.operation == '%':
                result = prev_num % curr_num

            # Add to history
            operation_symbol = {'*': '×', '/': '÷'}.get(self.operation, self.operation)
            history_entry = f"{self.previous} {operation_symbol} {self.current} = {result}"
            self.history.append(history_entry)

            # Format result
            if result == int(result):
                self.current = str(int(result))
            else:
                self.current = f"{result:.10g}"

            self.previous = ""
            self.operation = ""
            self.update_display()

        except:
            self.current = "Error"
            self.update_display()

    def clear_all(self):
        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.update_display()

    def clear_entry(self):
        self.current = "0"
        self.update_display()

    def backspace(self):
        if len(self.current) > 1 and self.current != "Error":
            self.current = self.current[:-1]
        else:
            self.current = "0"
        self.update_display()

    def update_display(self):
        self.display_var.set(self.current)

    def show_history(self):
        if not self.history:
            messagebox.showinfo("History", "No calculations yet!")
            return

        # Create history window
        history_window = tk.Toplevel(self.root)
        history_window.title("Calculation History")
        history_window.geometry("400x500")
        history_window.configure(bg='#2C3E50')

        # History label
        history_label = tk.Label(
            history_window,
            text="Calculation History",
            font=('Arial', 16, 'bold'),
            bg='#2C3E50',
            fg='#ECF0F1'
        )
        history_label.pack(pady=10)

        # Scrolled text for history
        history_text = scrolledtext.ScrolledText(
            history_window,
            font=('Arial', 11),
            bg='#ECF0F1',
            fg='#2C3E50',
            height=20,
            width=45
        )
        history_text.pack(padx=20, pady=10, fill='both', expand=True)

        # Add history entries
        for i, entry in enumerate(reversed(self.history), 1):
            history_text.insert(tk.END, f"{i}. {entry}\n")

        history_text.config(state='disabled')

        # Clear history button
        clear_btn = tk.Button(
            history_window,
            text="Clear History",
            font=('Arial', 12, 'bold'),
            bg='#E74C3C',
            fg='white',
            bd=0,
            relief='flat',
            command=lambda: self.clear_history(history_window),
            cursor='hand2'
        )
        clear_btn.pack(pady=10)

    def clear_history(self, window):
        self.history.clear()
        messagebox.showinfo("History Cleared", "Calculation history has been cleared!")
        window.destroy()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    calculator = Calculator()
    calculator.run()