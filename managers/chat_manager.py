
from PySide6.QtWidgets import QHBoxLayout

from cards.notification_bubble import NotificationBubble
from cards.input_card import InputCard 
from cards.list_card import ListCard  
from cards.payment_card import PaymentCard  
from cards.qrcodeGenerator import generate_upi_qr
from cards.qrChatBox import PaymentCard as QRPaymentCard
from automation.playwright2 import main as payment_automation

class ChatManager:

    def __init__(self, chatLayout):

        self.chatLayout = chatLayout
    
#PaymentCard:-
    def add_payment_card(self, person, amount, upi):
        row = QHBoxLayout()
        pay_card = PaymentCard(person, amount, upi)
        row.addWidget(pay_card)
        row.addStretch()
        self.chatLayout.addLayout(row)
        return pay_card                  # return so mainwindow can connect signals

 #Qr code card:-       
    def add_qr_payment_card(self, upi, person, amount):
        qr_path, upi_link = generate_upi_qr(
        upi,
        person,
        amount
    )

        row = QHBoxLayout()

        qr_card = QRPaymentCard(qr_path)

        row.addWidget(qr_card)
        row.addStretch()

        self.chatLayout.addLayout(row)

        qr_card.payment_done.connect(payment_automation)
        qr_card.payment_done.connect(qr_card.deleteLater)

        return qr_card
