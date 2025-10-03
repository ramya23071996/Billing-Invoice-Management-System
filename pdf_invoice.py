import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_pdf_invoice(customer, date, gst, items, total):
    safe_date = date.replace('/', '-')
    filename = f"{customer}_{safe_date}.pdf"

    folder = "invoices"
    if not os.path.exists(folder):
        os.makedirs(folder)
    filepath = os.path.join(folder, filename)
    c = canvas.Canvas(filepath, pagesize=A4)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 800, "INVOICE")
    c.setFont("Helvetica", 10)
    c.drawString(30, 780, f"Customer: {customer}")
    c.drawString(300, 780, f"Date: {date}")
    c.drawString(30, 765, f"GST No.: {gst}")
    c.line(30, 760, 550, 760)
    c.drawString(30, 740, "Items")
    y = 720
    for name, qty, price in items:
        c.drawString(30, y, f"{name} - Qty: {qty} Price: {price}")
        y -= 20
    c.drawString(30, y-10, f"Total Amount: ₹{total:.2f} (Incl. GST)")
    c.save()
    return filepath
