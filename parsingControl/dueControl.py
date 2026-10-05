import json
import re


def load_details():
    with open("details.json", "r") as file:
        return json.load(file)


def save_details(data):
    with open("details.json", "w") as file:
        json.dump(data, file, indent=4)


def due_control(text):
    text = text.lower().strip()

    data = load_details()

    # -------------------------
    # UPDATE RENT DUE DATE
    # -------------------------

    if "rent" in text and any(word in text for word in ["set", "change", "update"]):

        match = re.search(r"\b(?:to|on)\s+(\d{1,2})\b", text)

        if match:
            day = int(match.group(1))

            if 1 <= day <= 31:
                data["rent_due_day"] = day
                save_details(data)

                return f"Your rent due date has been updated to {day}."

            return "Please provide a valid day between 1 and 31."

    # -------------------------
    # UPDATE TIFFIN DUE DATE
    # -------------------------

    if "tiffin" in text and any(word in text for word in ["set", "change", "update"]):

        match = re.search(r"\b(?:to|on)\s+(\d{1,2})\b", text)

        if match:
            day = int(match.group(1))

            if 1 <= day <= 31:
                data["tiffin_due_day"] = day
                save_details(data)

                return f"Your tiffin due date has been updated to {day}."

            return "Please provide a valid day between 1 and 31."

    # -------------------------
    # READ BOTH DUE DATES
    # -------------------------

    if (
    ("rent" in text or "tiffin" in text)
    and any(word in text for word in ["due", "when", "date"])
):

        if "rent" in text and "tiffin" in text:
            return (
            f"Your rent is due on {data['rent_due_day']} "
            f"and your tiffin is due on {data['tiffin_due_day']}."
            )

        if "rent" in text:
            return f"Your rent is due on {data['rent_due_day']}."

        if "tiffin" in text:
            return f"Your tiffin is due on {data['tiffin_due_day']}."


    return None