import sqlite3

def init_db():
    conn = sqlite3.connect("sales.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT, date TEXT, gst_no TEXT, items TEXT,
            total REAL, pdf_path TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT, amount REAL
        )
    ''')
    conn.commit()
    conn.close()

def add_invoice(customer, date, gst_no, items, total, pdf_path):
    conn = sqlite3.connect("sales.db")
    c = conn.cursor()
    c.execute("INSERT INTO invoices (customer,date,gst_no,items,total,pdf_path) VALUES (?,?,?,?,?,?)",
              (customer, date, gst_no, items, total, pdf_path))
    c.execute("INSERT INTO sales (date, amount) VALUES (?,?)", (date, total))
    conn.commit()
    conn.close()

def get_sales(report_type, date_filter):
    conn = sqlite3.connect("sales.db")
    c = conn.cursor()
    if report_type == "Daily":
        c.execute("SELECT * FROM sales WHERE date=?", (date_filter,))
    else:  # Monthly
        c.execute("SELECT * FROM sales WHERE substr(date,1,7)=?", (date_filter,))
    data = c.fetchall()
    conn.close()
    return data
