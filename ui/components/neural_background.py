"""Fundo animado com efeito de rede neural para a tela inicial."""
import math
import random

from PyQt6.QtCore import QPointF, QTimer, Qt
from PyQt6.QtGui import QColor, QPainter, QPen
from PyQt6.QtWidgets import QWidget


class NeuralBackgroundWidget(QWidget):
    def __init__(self, parent=None, node_count: int = 34):
        super().__init__(parent)
        self.node_count = node_count
        self.nodes: list[QPointF] = []
        self.velocities: list[QPointF] = []
        self.max_distance = 180.0

        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAutoFillBackground(False)

        self._init_nodes(max(self.width(), 760), max(self.height(), 520))

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(32)

    def _init_nodes(self, width: int, height: int):
        self.nodes.clear()
        self.velocities.clear()

        for _ in range(self.node_count):
            x = random.uniform(0, width)
            y = random.uniform(0, height)
            angle = random.uniform(0, math.tau)
            speed = random.uniform(0.16, 0.42)

            self.nodes.append(QPointF(x, y))
            self.velocities.append(
                QPointF(math.cos(angle) * speed, math.sin(angle) * speed)
            )

    def resizeEvent(self, event):
        if not self.nodes:
            self._init_nodes(self.width(), self.height())
        super().resizeEvent(event)

    def _tick(self):
        width = max(self.width(), 1)
        height = max(self.height(), 1)

        for index, node in enumerate(self.nodes):
            velocity = self.velocities[index]
            x = node.x() + velocity.x()
            y = node.y() + velocity.y()

            if x <= 0 or x >= width:
                velocity.setX(-velocity.x())
                x = min(max(x, 0), width)

            if y <= 0 or y >= height:
                velocity.setY(-velocity.y())
                y = min(max(y, 0), height)

            self.nodes[index] = QPointF(x, y)

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        node_color = QColor(220, 224, 232, 85)
        glow_color = QColor(190, 194, 204, 20)

        for left in range(len(self.nodes)):
            for right in range(left + 1, len(self.nodes)):
                node_a = self.nodes[left]
                node_b = self.nodes[right]

                distance = math.hypot(node_a.x() - node_b.x(), node_a.y() - node_b.y())
                if distance > self.max_distance:
                    continue

                ratio = 1 - (distance / self.max_distance)
                alpha = int(52 * ratio)
                pen = QPen(QColor(176, 180, 190, alpha), 1)
                painter.setPen(pen)
                painter.drawLine(node_a, node_b)

        painter.setPen(Qt.PenStyle.NoPen)

        for node in self.nodes:
            painter.setBrush(glow_color)
            painter.drawEllipse(node, 5.2, 5.2)
            painter.setBrush(node_color)
            painter.drawEllipse(node, 2.1, 2.1)
