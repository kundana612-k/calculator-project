import tkinter as tk

def click(event):
    global expression
    expression += str(event.widget["text"])
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

root = tk.Tk()
root.title("Calculator")

expression = ""
input_text = tk.StringVar()

input_frame = tk.Entry(root, textvariable=input_text, font=("Arial", 20))
input_frame.grid(row=0, columnspan=4)

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

row = 1
col = 0

for button in buttons:
    btn = tk.Button(root, text=button, width=5, height=2, font=("Arial", 15))
    btn.grid(row=row, column=col)
    
    if button == "=":
        btn.config(command=equal)
    else:
        btn.bind("<Button-1>", click)

    col += 1
    if col > 3:
        col = 0
        row += 1

clear_btn = tk.Button(root, text="C", width=20, height=2, command=clear)
clear_btn.grid(row=row, columnspan=4)

root.mainloop()