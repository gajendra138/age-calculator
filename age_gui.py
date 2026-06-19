import tkinter as tk
from tkinter import messagebox
from datetime import date, datetime

def calculate_age():
    try:
        dob = datetime.strptime(entry.get(), "%d-%m-%Y").date()
        today = date.today()

        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1
            days += 30

        if months < 0:
            years -= 1
            months += 12

        result_label.config(
            text=f"Age: {years} years, {months} months, {days} days"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter DOB as DD-MM-YYYY"
        )

root = tk.Tk()
root.title("Age Calculator")
root.geometry("800x400")

title = tk.Label(root, text="Age Calculator", font=("Arial", 16))
title.pack(pady=10)

entry = tk.Entry(root, width=20)
entry.pack(pady=5)
entry.insert(0, "DD-MM-YYYY")

button = tk.Button(root, text="Calculate Age", command=calculate_age)
button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
