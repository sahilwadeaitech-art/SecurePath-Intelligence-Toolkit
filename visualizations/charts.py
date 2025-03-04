"""
Chart Components
Reusable visualization widgets for signal graphs,
channel distribution charts, and telemetry displays.
"""

import random
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame
from PyQt6.QtCore import Qt, QTimer, QRectF
from PyQt6.QtGui import QPainter, QColor, QPen, QLinearGradient, QFont

from core.themes import MidnightTheme


class SignalStrengthGraph(QWidget):
    """Animated signal strength line graph widget."""

    def __init__(self, title="Signal Strength", samples=60):
        super().__init__()
        self.title = title
        self.max_samples = samples
        self.data_points = [random.randint(-80, -30) for _ in range(samples)]
        self.setMinimumHeight(120)
        self.setMinimumWidth(200)

    def add_point(self, value):
        """Add a new data point to the graph."""
        self.data_points.append(value)
        if len(self.data_points) > self.max_samples:
            self.data_points.pop(0)
        self.update()

    def paintEvent(self, event):
        """Render the signal graph."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()

        # Background
        painter.fillRect(0, 0, w, h, QColor(MidnightTheme.BG_SECONDARY))

        if not self.data_points:
            return

        # Draw grid lines
        pen = QPen(QColor(MidnightTheme.BORDER_SUBTLE))
        pen.setWidth(1)
        painter.setPen(pen)
        for i in range(5):
            y = int(h * i / 4)
            painter.drawLine(0, y, w, y)

        # Draw signal line
        pen = QPen(QColor(MidnightTheme.ACCENT_CYAN))
        pen.setWidth(2)
        painter.setPen(pen)

        points = self.data_points
        x_step = w / max(len(points) - 1, 1)

        for i in range(1, len(points)):
            # Normalize: -90 dBm = bottom, -20 dBm = top
            y1 = h - ((points[i-1] + 90) / 70.0 * h)
            y2 = h - ((points[i] + 90) / 70.0 * h)
            x1 = (i - 1) * x_step
            x2 = i * x_step
            painter.drawLine(int(x1), int(y1), int(x2), int(y2))

        painter.end()


class ChannelDistribution(QWidget):
    """Bar chart showing channel utilization."""

    def __init__(self):
        super().__init__()
        self.channels = {
            1: 3, 2: 0, 3: 1, 4: 0, 5: 1, 6: 4,
            7: 0, 8: 1, 9: 0, 10: 0, 11: 3,
        }
        self.setMinimumHeight(100)
        self.setMinimumWidth(200)

    def set_data(self, channel_counts):
        """Update channel distribution data."""
        self.channels = channel_counts
        self.update()

    def paintEvent(self, event):
        """Render channel bars."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        padding = 20

        painter.fillRect(0, 0, w, h, QColor(MidnightTheme.BG_SECONDARY))

        if not self.channels:
            return

        max_val = max(self.channels.values()) or 1
        bar_count = len(self.channels)
        bar_width = max(4, (w - padding * 2) // bar_count - 4)

        for i, (channel, count) in enumerate(sorted(self.channels.items())):
            bar_height = int((count / max_val) * (h - padding * 2))
            x = padding + i * (bar_width + 4)
            y = h - padding - bar_height

            # Color based on congestion
            if count >= 4:
                color = QColor(MidnightTheme.STATUS_DANGER)
            elif count >= 2:
                color = QColor(MidnightTheme.STATUS_WARNING)
            else:
                color = QColor(MidnightTheme.ACCENT_CYAN)

            painter.fillRect(x, y, bar_width, bar_height, color)

            # Channel label
            painter.setPen(QColor(MidnightTheme.TEXT_MUTED))
            painter.setFont(QFont("Segoe UI", 8))
            painter.drawText(x, h - 4, str(channel))

        painter.end()
