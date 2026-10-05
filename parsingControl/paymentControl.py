import json


def load_details():
    with open("details.json", "r") as file:
        return json.load(file)


def payment_control(text):

    text = text.lower().strip()

    data = load_details()

    payment_words = ["pay", "payment", "send", "transfer"]

    if not any(word in text for word in payment_words):
        return None
#payment data loading:-

    # TIFFIN PAYMENT
    if "tiffin" in text:
        return {
            "type": "tiffin",
            "person": data["tiffinename"],
            "amount": data["tiffineamount"],
            "upi": data["tiffine_upi"]
        }

    # RENT PAYMENT
    if "rent" in text:
        return {
            "type": "rent",
            "person": data["landlordname"],
            "amount": data["landlordamount"],
            "upi": data["landloard_upi"]
        }

    return None