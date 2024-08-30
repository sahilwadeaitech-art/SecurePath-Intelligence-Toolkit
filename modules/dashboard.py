"""
Dashboard Module
Main overview panel displaying system metrics, recent activity,
and quick-access intelligence summaries.
"""

import random
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QGridLayout, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont

from core.themes import MidnightTheme


class MetricCard(QFrame):
    """Elevated metric display card."""

    def __init__(self, title, value, subtitle, color=None):
        super().__init__()
        self.setObjectName("card")
        self.color = color or MidnightTheme.ACCENT_CYAN

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)

        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet(f"""
            color: {MidnightTheme.TEXT_SECONDARY};
            font-size: 11px;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        """)
        layout.addWidget(title_label)

        # Value
        self.value_label = QLabel(str(value))
        self.value_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        self.value_label.setStyleSheet(f"color: {self.color};")
        layout.addWidget(self.value_label)

        # Subtitle
        sub_label = QLabel(subtitle)
        sub_label.setStyleSheet(f"""
            color: {MidnightTheme.TEXT_MUTED};
            font-size: 11px;
        """)
        layout.addWidget(sub_label)

    def update_value(self, value):
        self.value_label.setText(str(value))


class ActivityItem(QFrame):
    """Single activity log entry."""

    def __init__(self, timestamp, message, level="info"):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(12)

        # Indicator dot
        colors = {
            "info": MidnightTheme.ACCENT_CYAN,
            "success": MidnightTheme.STATUS_ACTIVE,
            "warning": MidnightTheme.STATUS_WARNING,
            "error": MidnightTheme.STATUS_DANGER,
        }
        dot = QLabel("\u25CF")
        dot.setStyleSheet(f"color: {colors.get(level, MidnightTheme.ACCENT_CYAN)}; font-size: 8px;")
        dot.setFixedWidth(16)
        layout.addWidget(dot)

        # Timestamp
        time_label = QLabel(timestamp)
        time_label.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED}; font-size: 11px;")
        time_label.setFixedWidth(60)
        layout.addWidget(time_label)

        # Message
        msg_label = QLabel(message)
        msg_label.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY}; font-size: 12px;")
        layout.addWidget(msg_label)
        layout.addStretch()


class DashboardModule(QWidget):
    """Main dashboard overview panel."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self._build_ui()
        self._start_telemetry()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(20)

        # Header
        header = QLabel("Intelligence Dashboard")
        header.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        header.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        layout.addWidget(header)

        subtitle = QLabel("Real-time system overview and monitoring telemetry")
        subtitle.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;")
        layout.addWidget(subtitle)

        # Metric cards row
        metrics_layout = QHBoxLayout()
        metrics_layout.setSpacing(16)

        self.packets_card = MetricCard(
            "Packets Analyzed", "12,847",
            "Simulated stream active",
            MidnightTheme.ACCENT_CYAN
        )
        self.networks_card = MetricCard(
            "Networks Detected", "18",
            "Simulated environment",
            MidnightTheme.ACCENT_BLUE
        )
        self.threats_card = MetricCard(
            "Security Score", "94%",
            "Router configuration",
            MidnightTheme.STATUS_ACTIVE
        )
        self.uptime_card = MetricCard(
            "Session Duration", "02:34:18",
            "Current learning session",
            MidnightTheme.ACCENT_PURPLE
        )

        metrics_layout.addWidget(self.packets_card)
        metrics_layout.addWidget(self.networks_card)
        metrics_layout.addWidget(self.threats_card)
        metrics_layout.addWidget(self.uptime_card)
        layout.addLayout(metrics_layout)

        # Bottom section
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(16)

        # Activity log
        activity_frame = QFrame()
        activity_frame.setObjectName("card")
        activity_layout = QVBoxLayout(activity_frame)
        activity_layout.setContentsMargins(16, 16, 16, 16)
        activity_layout.setSpacing(4)

        activity_title = QLabel("Recent Activity")
        activity_title.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        activity_title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        activity_layout.addWidget(activity_title)

        activities = [
            ("09:42", "WPA2 handshake simulation completed", "success"),
            ("09:38", "Packet stream analysis started", "info"),
            ("09:35", "Signal scanner detected 18 simulated networks", "info"),
            ("09:31", "Password strength test: 'admin123' rated weak", "warning"),
            ("09:28", "Router security audit completed - Score: 94%", "success"),
            ("09:24", "Protocol explorer loaded IEEE 802.11 frames", "info"),
            ("09:20", "Learning session initiated", "info"),
        ]

        for ts, msg, level in activities:
            activity_layout.addWidget(ActivityItem(ts, msg, level))

        activity_layout.addStretch()
        bottom_layout.addWidget(activity_frame, stretch=2)

        # Quick stats panel
        stats_frame = QFrame()
        stats_frame.setObjectName("card")
        stats_layout = QVBoxLayout(stats_frame)
        stats_layout.setContentsMargins(16, 16, 16, 16)
        stats_layout.setSpacing(12)

        stats_title = QLabel("Learning Progress")
        stats_title.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        stats_title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        stats_layout.addWidget(stats_title)

        progress_items = [
            ("WPA/WPA2 Fundamentals", 92),
            ("Handshake Analysis", 78),
            ("Packet Structure", 85),
            ("Signal Analysis", 64),
            ("Router Hardening", 71),
        ]

        for name, pct in progress_items:
            item_label = QLabel(f"{name} - {pct}%")
            item_label.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;")
            stats_layout.addWidget(item_label)

            bar = QProgressBar()
            bar.setValue(pct)
            bar.setFixedHeight(6)
            bar.setTextVisible(False)
            stats_layout.addWidget(bar)

        stats_layout.addStretch()
        bottom_layout.addWidget(stats_frame, stretch=1)

        layout.addLayout(bottom_layout)

    def _start_telemetry(self):
        """Start simulated telemetry updates."""
        self.telemetry_timer = QTimer()
        self.telemetry_timer.timeout.connect(self._update_telemetry)
        self.telemetry_timer.start(2000)

        self._packet_count = 12847

    def _update_telemetry(self):
        """Update dashboard metrics with simulated data."""
        self._packet_count += random.randint(12, 48)
        self.packets_card.update_value(f"{self._packet_count:,}")
