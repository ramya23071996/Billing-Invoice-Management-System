import os
from tkinter import Tk, Label, Entry, Button, StringVar, messagebox, Toplevel
from tkcalendar import Calendar
from pdf_invoice import generate_pdf_invoice   # Import from pdf_invoice.py
from db import init_db, add_invoice

class InvoiceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Billing & Invoice System")
        self.root.geometry("600x600")
        init_db()

        # GUI Elements
        Label(root, text="Customer Name").place(x=30, y=30)
        self.customer_var = StringVar()
        Entry(root, textvariable=self.customer_var).place(x=200, y=30)

        Label(root, text="Date").place(x=30, y=70)
        self.date_var = StringVar()
        Entry(root, textvariable=self.date_var).place(x=200, y=70)
        Button(root, text="Select Date", command=self.select_date).place(x=400, y=70)

        Label(root, text="GST No").place(x=30, y=110)
        self.gst_var = StringVar()
        Entry(root, textvariable=self.gst_var).place(x=200, y=110)

        Label(root, text="Items (comma separated: name|qty|price)").place(x=30, y=150)
        self.items_var = StringVar()
        Entry(root, textvariable=self.items_var, width=50).place(x=30, y=180)

        Button(root, text="Generate Invoice PDF", command=self.save_invoice).place(x=200, y=220)

    def select_date(self):
        top = Toplevel(self.root)
        cal = Calendar(top, selectmode='day')
        cal.pack()
        def grab_date():
            self.date_var.set(cal.get_date())
            top.destroy()
        Button(top, text="Select", command=grab_date).pack()

    def save_invoice(self):
        customer = self.customer_var.get()
        date = self.date_var.get()
        gst = self.gst_var.get()
        items_str = self.items_var.get()

        items = [i.split('|') for i in items_str.split(',')]
        total = sum(int(qty) * float(price) for _, qty, price in items)
        pdf_file = generate_pdf_invoice(customer, date, gst, items, total)
        add_invoice(customer, date, gst, str(items), total, pdf_file)

        messagebox.showinfo("Success", f"Invoice Generated: {pdf_file}")
