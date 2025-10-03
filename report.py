from tkinter import Toplevel, Label, Entry, Button, StringVar
from db import get_sales

def show_report():
    top = Toplevel()
    top.title("Sales Report")
    top.geometry("400x400")

    Label(top, text="Report Type (Daily/Monthly)").pack()
    report_type_var = StringVar()
    Entry(top, textvariable=report_type_var).pack()

    Label(top, text="Date (yyyy-mm-dd for daily or yyyy-mm for monthly)").pack()
    date_var = StringVar()
    Entry(top, textvariable=date_var).pack()

    result_label = Label(top, text="", wraplength=350)
    result_label.pack()

    def get_report():
        data = get_sales(report_type_var.get(), date_var.get())
        total_sales = sum([float(row[2]) for row in data])
        result_label.config(text=f"Total Sales: ₹{total_sales:.2f}\n\nDetails:\n" +
                                "\n".join([f"{row[1]}: ₹{row[2]}" for row in data]))
    Button(top, text="Generate", command=get_report).pack()
