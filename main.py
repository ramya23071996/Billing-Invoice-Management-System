import tkinter as tk
from invoice import InvoiceApp
from report import show_report

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Billing & Invoice System")
    root.geometry("700x650")

    app = InvoiceApp(root)

    # Add the report button below your existing widgets
    report_btn = tk.Button(root, text="Show Sales Report", command=show_report)
    report_btn.place(x=200, y=260)  # Position button below other widgets

    root.mainloop()
