from tkinter import *

def calculate():
    try:
        kilo = float(weight_entry.get())
        boy = float(height_entry.get())

        bmi = kilo / (boy ** 2)
        result_label.config(text=f"BMI: {bmi:.2f} - {comment(bmi)}")
    except:
        result_label.config(text="Geçerli değer gir!")


def comment(bmi):
    if 18.5 > bmi:
        return "Zayıf"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Fazla kilolu"
    elif bmi > 30:
        return "Obez"


window = Tk()
window.title("BMI Calculator")
window.geometry("335x235")
window.config(padx=20,pady=20)

weight_label = Label(window,text="Enter Your Weight (kg)")
weight_label.pack()
weight_entry = Entry(window,width=12)
weight_entry.pack()

height_label = Label(window,text="Enter Your Height (cm)")
height_label.pack()
height_entry = Entry(window,width=12)
height_entry.pack()


calculate_button = Button(window,text="Calculate",command=calculate)
calculate_button.pack()

result_label = Label(window, text="")
result_label.pack()

window.mainloop()



