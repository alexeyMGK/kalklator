import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
      
        
        # Настройка сетки
        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)
        
        # Создание кнопок
        for button_info in buttons:
            text = button_info[0]
            row = button_info[1]
            col = button_info[2]
            bg_color = button_info[3]
            colspan = button_info[4] if len(button_info) > 4 else 1
            
            btn = tk.Button(
                self.root,
                text=text,
                font=button_font,
                bg=bg_color,
                fg='white',
                activebackground='#616161',
                activeforeground='white',
                relief=tk.FLAT,
                bd=0,
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky='nsew')
            
            # Делаем кнопку 0 шире
            if text == '0':
                btn.grid(columnspan=2)
    
    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_var.set("")
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression)
        elif char == '=':
            try:
                # Заменяем символ умножения на правильный
                expression = self.expression.replace('×', '*')
                result = eval(expression)
                self.display_var.set(result)
                self.expression = str(result)
            except:
                self.display_var.set("Ошибка")
                self.expression = ""
        else:
            # Заменяем символ умножения для отображения
            if char == '×':
                self.expression += '*'
            else:
                self.expression += char
            self.display_var.set(self.expression.replace('*', '×'))

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()