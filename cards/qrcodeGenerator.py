import qrcode
from urllib.parse import urlencode


def generate_upi_qr(upi_id, name, amount, filename="payment_qr.png"):

    payment_data = {
        "pa": upi_id,
        "pn": name,
        "am": f"{amount:.2f}",
        "cu": "INR"
    }

    query_string = urlencode(payment_data)
    upi_link = f"upi://pay?{query_string}"

    qr = qrcode.make(upi_link)
    qr.save(filename)

    return filename, upi_link