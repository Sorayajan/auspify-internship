import tkinter as tk

window = tk.Tk()
window.title("Calculator")

window.geometry("500x500")



display =tk.Entry(window, font=("Arial",24), justify="right")
display.grid(row=0, column=0, columnspan=4)

def press(value):
    display.insert(tk.END, value)
def clear():
    display.delete(0,tk.END)

def Calculate():
    try:
        expression = display.get()
        if not all(c in "0123456789+-*/." for c in expression):
            raise ValueError
        result = eval(expression)
        clear()
        press(result)

    except(SyntaxError,ValueError,ZeroDivisionError):
        clear()
        press("ERROR")
         

button7 = tk.Button(window, text="7", width=5, height=2, command=lambda : press("7"))
button7.grid(row=1, column=0)

button8 = tk.Button(window, text="8", width=5, height=2, command=lambda:press("8") )
button8.grid(row=1, column=1)

button9 = tk.Button(window, text="9", width=5, height=2, command=lambda:press("9") )
button9.grid(row=1, column=2)


button4 = tk.Button(window, text="4", width=5, height=2, command=lambda:press("4") )
button4.grid(row=2, column=0)

button5 = tk.Button(window, text="5", width=5, height=2, command=lambda:press("5") )
button5.grid(row=2, column=1)

button6 = tk.Button(window, text="6", width=5, height=2, command=lambda:press("6") )
button6.grid(row=2, column=2)

button1 = tk.Button(window, text="1", width=5, height=2, command=lambda:press("1") )
button1.grid(row=3, column=0)


button2 = tk.Button(window, text="2", width=5, height=2, command=lambda:press("2") )
button2.grid(row=3, column=1)

button3 = tk.Button(window, text="3", width=5, height=2, command=lambda:press("3") )
button3.grid(row=3, column=2)


button0 = tk.Button(window, text="0", width=5, height=2, command=lambda:press("0") )
button0.grid(row=4, column=1)

plus = tk.Button(window, text="+", width=5, height=2, command=lambda:press("+"))
plus.grid(row=1, column=3)

minus = tk.Button(window, text="-", width=5, height=2, command=lambda:press("-"))
minus.grid(row=2, column=3)

multiply= tk.Button(window, text="*", width=5, height=2, command=lambda:press("*"))
multiply.grid(row=3,column=3)

divide = tk.Button(window, text="/", width=5, height=2, command=lambda:press("/"))
divide.grid(row=4, column=3)

clear_button= tk.Button(window, text="C", width=5, height=2, command=clear)
clear_button.grid(row=4, column=0)

equals_button = tk.Button(window, text="=", width=5, height=2, command=Calculate)
equals_button.grid(row=4, column=2)

window.mainloop()