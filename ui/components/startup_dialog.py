"""Tela inicial do aplicativo."""
from PyQt6.QtCore import QEasingCurve, QPropertyAnimation, Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QDialog,
    QGraphicsOpacityEffect,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.paths import resource_path
from app.version import APP_NAME
from ui.components.neural_background import NeuralBackgroundWidget


BG = "#000000"
ACCENT = "#1976ff"
TEXT = "#ffffff"
TEXT2 = "#aeb8d6"


class StartupDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(APP_NAME)
        self.setModal(True)
        self.setFixedSize(760, 520)
        self._animations = []
        self._setup_ui()

    def _setup_ui(self):
        self.setStyleSheet(f"""
            QDialog {{
                background: {BG};
            }}
            QLabel {{
                background: transparent;
                border: none;
            }}
        """)

        self.background = NeuralBackgroundWidget(self)
        self.background.setGeometry(self.rect())
        self.background.lower()

        self.content = QWidget(self)
        self.content.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.content.setGeometry(self.rect())

        layout = QVBoxLayout(self.content)
        layout.setContentsMargins(42, 42, 42, 34)
        layout.setSpacing(18)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addStretch()

        self.logo = QLabel()
        self.logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pixmap = QPixmap(resource_path("assets/axiel_pdf_logo.png"))
        if not pixmap.isNull():
            self.logo.setPixmap(
                pixmap.scaled(
                    560,
                    320,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            self.logo.setText(APP_NAME)
            self.logo.setStyleSheet(f"color: {TEXT}; font-size: 34px; font-weight: 700;")
        layout.addWidget(self.logo, alignment=Qt.AlignmentFlag.AlignCenter)

        self.subtitle = QLabel("Automação de PDFs com inteligência artificial")
        self.subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.subtitle.setStyleSheet(f"color: {TEXT2}; font-size: 14px;")
        layout.addWidget(self.subtitle)

        layout.addStretch()

        self.enter_button = QPushButton("Entrar")
        self.enter_button.setFixedSize(150, 38)
        self.enter_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.enter_button.clicked.connect(self.accept)
        self.enter_button.setStyleSheet(f"""
            QPushButton {{
                background: {ACCENT};
                color: white;
                border: none;
                border-radius: 7px;
                font-size: 13px;
                font-weight: 700;
            }}
            QPushButton:hover {{
                background: #2f86ff;
            }}
        """)
        layout.addWidget(self.enter_button, alignment=Qt.AlignmentFlag.AlignCenter)

        self._setup_animations()

    def resizeEvent(self, event):
        self.background.setGeometry(self.rect())
        self.content.setGeometry(self.rect())
        super().resizeEvent(event)

    def _setup_animations(self):
        for widget, duration in (
            (self.logo, 900),
            (self.subtitle, 1150),
            (self.enter_button, 1400),
        ):
            effect = QGraphicsOpacityEffect(widget)
            effect.setOpacity(0.0)
            widget.setGraphicsEffect(effect)

            animation = QPropertyAnimation(effect, b"opacity", self)
            animation.setDuration(duration)
            animation.setStartValue(0.0)
            animation.setEndValue(1.0)
            animation.setEasingCurve(QEasingCurve.Type.InOutCubic)
            animation.start()
            self._animations.append(animation)
