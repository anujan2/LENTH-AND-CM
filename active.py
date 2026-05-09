import tkinter as tk

def convert():
    try:
        inches = float(entry.get())

        cm = inches * 2.54

        result_label.config(text="cm: " + str(cm) + " | length: " + str(cm))
    except:
        result_label.config(text="enter a valid number")

window = tk.Tk()
window.title("Inch Converter")

label = tk.Label(window, text="enter length in inches")
label.pack()

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text="convert", command=convert)
button.pack()

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()