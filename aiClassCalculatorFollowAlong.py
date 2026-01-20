#import libraries needed for a calculator app in python
import tkinter as tk
from tkinter import ttk
import math

#create a class for the calculator app
class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.configure(bg='white')
        self.root.resizable(False, False)
        # self.root.iconbitmap('calculator.ico')

        #create a frame for the input and output
        self.input_frame = tk.Frame(self.root, bg='white')
        self.input_frame.pack(pady=10)

        #create an input field for the user to enter expression
        self.input_field = tk.Entry(self.input_frame, font=('Arial', 16), width=20, borderwidth=2, relief='groove')
        self.input_field.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        #create a frame for the buttons
        self.button_frame = tk.Frame(self.root, bg='white')
        self.button_frame.pack(pady=10)

        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+'],
            ['C']
        ]

        for i, row in enumerate(buttons):
            for j, button_text in enumerate(row):
                if button_text == 'C':
                    button = tk.Button(self.button_frame, text=button_text, font=('Arial', 12), width=28, command=lambda: self.click_button(button_text))
                    button.grid(row=i, column=j, columnspan=4, padx=5, pady=5)
                else:
                    button = tk.Button(self.button_frame, text=button_text, font=('Arial', 12), width=6, command=lambda text=button_text: self.click_button(text))
                    button.grid(row=i, column=j, padx=5, pady=5)

    def click_button(self, button):
        if button == 'C':
            self.input_field.delete(0, tk.END)
        elif button == '=':
            try:
                result = eval(self.input_field.get())
                self.input_field.delete(0, tk.END)
                self.input_field.insert(0, str(result))
            except Exception as e:
                self.input_field.delete(0, tk.END)
                self.input_field.insert(0, "Error")
        else:
            self.input_field.insert(tk.END, button)


if __name__ == '__main__':
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
    
