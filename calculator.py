import tkinter as tk

root = tk.Tk()
root.title("GUI Calculator")
root.geometry("300x400")

entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.pack(fill="both", padx=10, pady=10)

def click(value):
    if value == "=":
        try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif value == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, value)

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "C","0","=","+"
]

frame = tk.Frame(root)
frame.pack()

row = col = 0
for b in buttons:
    btn = tk.Button(
        frame,
        text=b,
        font=("Arial", 18),
        width=5,
        height=2,
        command=lambda x=b: click(x)
    )
    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col == 4:
        col = 0
        row += 1

root.mainloop()
