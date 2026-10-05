# import json
# from datetime import datetime
# from plyer import notification


# # Load details.json
# with open("details.json", "r") as file:
#     details = json.load(file)


# # Get today's date
# today = datetime.now().day


# # Check rent
# if today == details["rent_due_day"]:

#     notification.notify(
#         title="BEE - Rent Payment",
#         message="Your rent payment is due today.",
#         timeout=10
#     )


# # Check mess
# if today == details["tiffin_due_day"]:

#     notification.notify(
#         title="BEE - Mess Payment",
#         message="Your mess payment is due today.",
#         timeout=10
#     )

