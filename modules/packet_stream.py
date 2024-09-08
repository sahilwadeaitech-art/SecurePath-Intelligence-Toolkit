"""
Packet Stream Visualization Module
Real-time simulated packet stream analysis with protocol
breakdowns, frame inspection, and timing visualization.
"""

import random
import time
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QTextEdit, QPushButton, QComboBox,
    QProgressBar, QGridLayout, QScrollArea
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QTextCursor, QColor

from core.themes import MidnightTheme


class PacketEntry:
    """Simulated packet data structure."""

    FRAME_TYPES = [
        ("Beacon", "802.11 Management", "#00D4FF"),
        ("Probe Request", "802.11 Management", "#4A9EFF"),
        ("Probe Response", "802.11 Management", "#4A9EFF"),
        ("Authentication", "802.11 Management", "#FF9F43"),
        ("Association Req", "802.11 Management", "#6C63FF"),
        ("Association Resp", "802.11 Management", "#6C63FF"),
        ("EAPOL Key 1/4", "802.1X", "#2ED573"),
        ("EAPOL Key 2/4", "802.1X", "#2ED573"),
        ("EAPOL Key 3/4", "802.1X", "#2ED573"),
        ("EAPOL Key 4/4", "802.1X", "#2ED573"),
        ("Data", "802.11 Data", "#8B95A8"),
        ("ACK", "802.11 Control", "#5A6478"),
        ("Deauthentication", "802.11 Management", "#FF6B6B"),
    ]

    @classmethod
    def generate(cls):
        """Generate a random simulated packet."""
        frame_type, protocol, color = random.choice(cls.FRAME_TYPES)
        src_mac = cls._random_mac()
        dst_mac = cls._random_mac()
        size = random.randint(24, 1500)
        channel = random.choice([1, 6, 11, 36, 40, 44, 48])
        signal = random.randint(-85, -30)
        timestamp = time.strftime("%H:%M:%S") + f".{random.randint(100, 999)}"

        return {
            "timestamp": timestamp,
            "frame_type": frame_type,
            "protocol": protocol,
            "color": color,
            "src": src_mac,
            "dst": dst_mac,
            "size": size,
            "channel": channel,
            "signal": signal,
        }

    @staticmethod
    def _random_mac():
        """Generate a random MAC address."""
        return ":".join(f"{random.randint(0, 255):02x}" for _ in range(6))


class PacketStreamModule(QWidget):
    """Live packet stream visualization panel."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.is_streaming = False
        self.packet_count = 0
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Packet Stream Analysis")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        # Controls
        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "All Frames", "Management", "Control", "Data", "EAPOL Only"
        ])
        self.filter_combo.setFixedWidth(160)
        header_layout.addWidget(self.filter_combo)

        self.start_btn = QPushButton("\u25B6  Start Capture")
        self.start_btn.setObjectName("primary")
        self.start_btn.setFixedWidth(140)
        self.start_btn.clicked.connect(self._toggle_stream)
        header_layout.addWidget(self.start_btn)

        layout.addLayout(header_layout)

        # Stats bar
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(24)

        self.stats_labels = {}
        stats_data = [
            ("packets", "Packets: 0"),
            ("rate", "Rate: 0 pkt/s"),
            ("channel", "Channel: --"),
            ("signal", "Avg Signal: -- dBm"),
        ]
        for key, text in stats_data:
            label = QLabel(text)
            label.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;")
            self.stats_labels[key] = label
            stats_layout.addWidget(label)

        stats_layout.addStretch()
        layout.addLayout(stats_layout)

        # Main content split
        content_layout = QHBoxLayout()
        content_layout.setSpacing(16)

        # Packet stream terminal
        stream_frame = QFrame()
        stream_frame.setObjectName("card")
        stream_layout = QVBoxLayout(stream_frame)
        stream_layout.setContentsMargins(12, 12, 12, 12)

        stream_header = QLabel("\u25CF  Live Packet Stream")
        stream_header.setStyleSheet(f"color: {MidnightTheme.ACCENT_CYAN}; font-size: 12px; font-weight: 500;")
        stream_layout.addWidget(stream_header)

        self.stream_display = QTextEdit()
        self.stream_display.setReadOnly(True)
        self.stream_display.setFont(QFont("JetBrains Mono", 11))
        self.stream_display.setStyleSheet(f"""
            QTextEdit {{
                background-color: {MidnightTheme.BG_PRIMARY};
                color: {MidnightTheme.TEXT_PRIMARY};
                border: 1px solid {MidnightTheme.BORDER_SUBTLE};
                border-radius: 8px;
                padding: 8px;
            }}
        """)
        # Initial content
        self.stream_display.setHtml(self._format_initial_stream())
        stream_layout.addWidget(self.stream_display)

        content_layout.addWidget(stream_frame, stretch=3)

        # Packet detail panel
        detail_frame = QFrame()
        detail_frame.setObjectName("card")
        detail_layout = QVBoxLayout(detail_frame)
        detail_layout.setContentsMargins(16, 16, 16, 16)
        detail_layout.setSpacing(8)

        detail_title = QLabel("Frame Inspector")
        detail_title.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        detail_title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        detail_layout.addWidget(detail_title)

        # Frame fields
        fields = [
            ("Frame Type:", "Beacon"),
            ("Protocol:", "IEEE 802.11"),
            ("Subtype:", "0x08 Management"),
            ("Source:", "aa:bb:cc:11:22:33"),
            ("Destination:", "ff:ff:ff:ff:ff:ff"),
            ("BSSID:", "aa:bb:cc:11:22:33"),
            ("Channel:", "6 (2.437 GHz)"),
            ("Signal:", "-42 dBm"),
            ("Frame Size:", "256 bytes"),
            ("Sequence:", "#4821"),
            ("Timestamp:", "09:42:18.347"),
        ]

        for field_name, field_value in fields:
            row = QHBoxLayout()
            name_lbl = QLabel(field_name)
            name_lbl.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED}; font-size: 11px;")
            name_lbl.setFixedWidth(90)
            row.addWidget(name_lbl)

            val_lbl = QLabel(field_value)
            val_lbl.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY}; font-size: 12px;")
            row.addWidget(val_lbl)
            row.addStretch()

            detail_layout.addLayout(row)

        detail_layout.addStretch()

        # Hex dump preview
        hex_label = QLabel("Hex Dump (first 32 bytes)")
        hex_label.setStyleSheet(f"color: {MidnightTheme.ACCENT_CYAN}; font-size: 11px; margin-top: 12px;")
        detail_layout.addWidget(hex_label)

        hex_content = QLabel(
            "80 00 00 00 FF FF FF FF\n"
            "FF FF AA BB CC 11 22 33\n"
            "AA BB CC 11 22 33 E0 12\n"
            "B4 81 7A 2C 00 00 00 00"
        )
        hex_content.setFont(QFont("JetBrains Mono", 10))
        hex_content.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; line-height: 1.4;")
        detail_layout.addWidget(hex_content)

        content_layout.addWidget(detail_frame, stretch=1)

        layout.addLayout(content_layout)

    def _format_initial_stream(self):
        """Generate initial packet stream content."""
        lines = []
        for _ in range(20):
            pkt = PacketEntry.generate()
            color = pkt["color"]
            lines.append(
                f'<span style="color: {MidnightTheme.TEXT_MUTED};">{pkt["timestamp"]}</span>'
                f'  <span style="color: {color};">[{pkt["frame_type"]:>18}]</span>'
                f'  <span style="color: {MidnightTheme.TEXT_SECONDARY};">{pkt["src"]} \u2192 {pkt["dst"]}</span>'
                f'  <span style="color: {MidnightTheme.TEXT_MUTED};">Ch:{pkt["channel"]:>2} '
                f'{pkt["signal"]}dBm {pkt["size"]}B</span>'
            )
        return "<br>".join(lines)

    def _toggle_stream(self):
        """Toggle packet stream on/off."""
        if self.is_streaming:
            self.is_streaming = False
            self.stream_timer.stop()
            self.start_btn.setText("\u25B6  Start Capture")
            self.start_btn.setObjectName("primary")
        else:
            self.is_streaming = True
            self.start_btn.setText("\u25A0  Stop Capture")
            self.stream_timer = QTimer()
            self.stream_timer.timeout.connect(self._add_packet)
            self.stream_timer.start(self.config.PACKET_STREAM_RATE)

    def _add_packet(self):
        """Add a new simulated packet to the stream."""
        pkt = PacketEntry.generate()
        self.packet_count += 1
        color = pkt["color"]

        html_line = (
            f'<span style="color: {MidnightTheme.TEXT_MUTED};">{pkt["timestamp"]}</span>'
            f'  <span style="color: {color};">[{pkt["frame_type"]:>18}]</span>'
            f'  <span style="color: {MidnightTheme.TEXT_SECONDARY};">{pkt["src"]} \u2192 {pkt["dst"]}</span>'
            f'  <span style="color: {MidnightTheme.TEXT_MUTED};">Ch:{pkt["channel"]:>2} '
            f'{pkt["signal"]}dBm {pkt["size"]}B</span>'
        )

        self.stream_display.append(html_line)

        # Auto-scroll
        cursor = self.stream_display.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.stream_display.setTextCursor(cursor)

        # Update stats
        self.stats_labels["packets"].setText(f"Packets: {self.packet_count:,}")
        self.stats_labels["rate"].setText(f"Rate: {random.randint(15, 35)} pkt/s")
        self.stats_labels["channel"].setText(f"Channel: {pkt['channel']}")
        self.stats_labels["signal"].setText(f"Avg Signal: {pkt['signal']} dBm")
