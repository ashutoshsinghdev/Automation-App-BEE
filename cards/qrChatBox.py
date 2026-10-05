from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QSizePolicy
)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QPixmap, QResizeEvent


class ResponsiveQRLabel(QLabel):
    """Internal helper to keep the QR code square and responsive."""
    def __init__(self, pixmap: QPixmap):
        super().__init__()
        self._original_pixmap = pixmap
        self.setAlignment(Qt.AlignCenter)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.setMinimumSize(120, 120)

    def resizeEvent(self, event: QResizeEvent):
        super().resizeEvent(event)
        if not self._original_pixmap.isNull():
            scaled_pixmap = self._original_pixmap.scaled(
                self.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.setPixmap(scaled_pixmap)


class PaymentCard(QWidget):

    payment_done = Signal()

    def __init__(self, qr_path):
        super().__init__()

        # --- QR IMAGE ---
        original_pixmap = QPixmap(qr_path)
        qr_label = ResponsiveQRLabel(original_pixmap)

        # --- DONE BUTTON ---
        done_btn = QPushButton("Done")
        done_btn.clicked.connect(self._on_done)

        # --- MAIN LAYOUT ---
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(8)
        layout.addWidget(qr_label)
        layout.addWidget(done_btn)
        self.setLayout(layout)

        # --- SIZING & EXPANSION ---
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.setMinimumWidth(160)
        self.setMaximumWidth(350)

        # --- CARD STYLE ---
        self.setAttribute(Qt.WA_StyledBackground, True)

        self.setStyleSheet("""
        QWidget {
            background-color: rgba(0,0,0,255);
            border: 2px solid rgba(80,80,80,100);
            border-radius: 10px;
        }

        QLabel {
            background: transparent;
            border: none;
            color: #cccccc;
            font-size: 13px;
        }

        QPushButton {
            background: #2d89ef;
            color: white;
            border-radius: 6px;
            padding: 6px 16px;
            border: none;
        }

        QPushButton:hover {
            background: #4da3ff;
        }
        """)

    def _on_done(self):
        print("Payment done")
        self.payment_done.emit()