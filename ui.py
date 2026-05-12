import tkinter as tk
from functions_Main_Data import validation,calculate


window = tk.Tk()
window.title("Rome_Numbers")
window.geometry("400x500")


def convert():
    input_data = entry_box.get()
    input_data = input_data.upper()
    check_result = validation(input_data)
    if check_result[0] == False:
        result_label.config(text=check_result[1])
    else:
        result_data = calculate(input_data)
        result_label.config(text=f"Sonuç = {result_data}")


entry_box = tk.Entry(window)
entry_box.pack(pady=20)
button = tk.Button(window, text ="convert",command=convert)
button.pack(pady=20)
result_label = tk.Label(window)
result_label.pack(pady=30)








window.mainloop()
