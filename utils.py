def get_gst_amount(amount, gst_rate):
    return amount * gst_rate / 100.0

def format_currency(value):
    return f"₹{value:.2f}"
