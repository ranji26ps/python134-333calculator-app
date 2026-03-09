import tkinter as tk

def press(num):
    global expression
    expression = expression + str(num)
    equation.set(expression)

def equal():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set("error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

root = tk.Tk()
root.title("Calculator App")
root.geometry("300x400")
root.configure(bg="#2c3e50")

expression = ""
equation = tk.StringVar()

entry = tk.Entry(root, textvariable=equation, font=("Arial",20),
                 bd=10, relief="sunken", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

frame = tk.Frame(root, bg="#2c3e50")
frame.pack()

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

for (text,row,col) in buttons:
    if text == "=":
        btn = tk.Button(frame,text=text,width=5,height=2,
                        font=("Arial",16),
                        bg="#27ae60",fg="white",
                        command=equal)
    else:
        btn = tk.Button(frame,text=text,width=5,height=2,
                        font=("Arial",16),
                        bg="#34495e",fg="white",
                        command=lambda t=text: press(t))
    btn.grid(row=row,column=col,padx=5,pady=5)

clear_btn = tk.Button(root,text="CLEAR",font=("Arial",16),
                      bg="#e74c3c",fg="white",
                      command=clear)
clear_btn.pack(fill="both",padx=10,pady=5)

root.mainloop()