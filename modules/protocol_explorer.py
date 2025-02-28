"""
Protocol Explorer Module
Interactive IEEE 802.11 protocol reference with frame
structure visualization and field-level documentation.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QComboBox, QTextEdit, QScrollArea,
    QGridLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from core.themes import MidnightTheme


PROTOCOLS = {
    "beacon": {
        "name": "Beacon Frame",
        "type": "Management (Subtype 0x08)",
        "description": (
            "Beacon frames are periodically transmitted by access points "
            "to announce network presence. They contain essential network "
            "information including SSID, supported rates, and capabilities."
        ),
        "fields": [
            ("Frame Control", "2 bytes", "Protocol version, type, subtype flags"),
            ("Duration/ID", "2 bytes", "NAV duration or association ID"),
            ("Destination", "6 bytes", "Broadcast (FF:FF:FF:FF:FF:FF)"),
            ("Source", "6 bytes", "AP MAC address (transmitter)"),
            ("BSSID", "6 bytes", "Basic Service Set Identifier"),
            ("Sequence Control", "2 bytes", "Fragment and sequence numbers"),
            ("Timestamp", "8 bytes", "Microsecond timer from AP"),
            ("Beacon Interval", "2 bytes", "Time between beacons (TUs)"),
            ("Capability Info", "2 bytes", "ESS, privacy, short preamble flags"),
            ("SSID Element", "Variable", "Network name (0-32 bytes)"),
            ("Supported Rates", "Variable", "Data rates supported by AP"),
            ("DS Parameter", "3 bytes", "Current channel number"),
            ("RSN Information", "Variable", "Security capabilities (WPA2/3)"),
        ],
    },
    "eapol": {
        "name": "EAPOL-Key Frame",
        "type": "802.1X Authentication",
        "description": (
            "Extensible Authentication Protocol over LAN key frames "
            "are used during the WPA/WPA2 4-way handshake to exchange "
            "nonces and derive session keys."
        ),
        "fields": [
            ("Protocol Version", "1 byte", "EAPOL version (usually 0x02)"),
            ("Packet Type", "1 byte", "0x03 = EAPOL-Key"),
            ("Body Length", "2 bytes", "Length of key descriptor"),
            ("Descriptor Type", "1 byte", "0x02 = RSN Key Descriptor"),
            ("Key Information", "2 bytes", "Key type, install, ACK, MIC flags"),
            ("Key Length", "2 bytes", "Temporal key length (16 for CCMP)"),
            ("Replay Counter", "8 bytes", "Anti-replay protection"),
            ("Key Nonce", "32 bytes", "ANonce or SNonce"),
            ("Key IV", "16 bytes", "Initialization vector"),
            ("Key RSC", "8 bytes", "Receive sequence counter"),
            ("Key MIC", "16 bytes", "Message integrity code"),
            ("Key Data Length", "2 bytes", "Length of key data field"),
            ("Key Data", "Variable", "Encrypted GTK or RSN IE"),
        ],
    },
    "auth": {
        "name": "Authentication Frame",
        "type": "Management (Subtype 0x0B)",
        "description": (
            "Authentication frames establish identity between "
            "station and AP. In Open System auth, this is a simple "
            "two-frame exchange before association."
        ),
        "fields": [
            ("Frame Control", "2 bytes", "Type: Management, Subtype: Auth"),
            ("Duration", "2 bytes", "NAV setting"),
            ("Destination", "6 bytes", "Receiver MAC address"),
            ("Source", "6 bytes", "Transmitter MAC address"),
            ("BSSID", "6 bytes", "AP MAC address"),
            ("Sequence Control", "2 bytes", "Sequence number"),
            ("Auth Algorithm", "2 bytes", "0x0000=Open, 0x0001=Shared Key"),
            ("Auth Seq Number", "2 bytes", "Transaction sequence (1 or 2)"),
            ("Status Code", "2 bytes", "0x0000 = Success"),
        ],
    },
    "deauth": {
        "name": "Deauthentication Frame",
        "type": "Management (Subtype 0x0C)",
        "description": (
            "Deauthentication frames terminate an existing "
            "authentication. Can be sent by either party. "
            "WPA3/802.11w protects these with PMF."
        ),
        "fields": [
            ("Frame Control", "2 bytes", "Type: Management, Subtype: Deauth"),
            ("Duration", "2 bytes", "NAV duration value"),
            ("Destination", "6 bytes", "Target station address"),
            ("Source", "6 bytes", "Sender address"),
            ("BSSID", "6 bytes", "BSS identifier"),
            ("Sequence Control", "2 bytes", "Sequence tracking"),
            ("Reason Code", "2 bytes", "Cause of deauthentication"),
        ],
    },
}



class FieldRow(QFrame):
    """Protocol field display row."""

    def __init__(self, name, size, description):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 6, 12, 6)
        layout.setSpacing(12)

        name_label = QLabel(name)
        name_label.setFixedWidth(140)
        name_label.setStyleSheet(f"""
            color: {MidnightTheme.ACCENT_CYAN};
            font-size: 12px;
            font-weight: 500;
        """)
        layout.addWidget(name_label)

        size_label = QLabel(size)
        size_label.setFixedWidth(80)
        size_label.setStyleSheet(f"""
            color: {MidnightTheme.ACCENT_PURPLE};
            font-size: 11px;
            font-family: 'JetBrains Mono', monospace;
        """)
        layout.addWidget(size_label)

        desc_label = QLabel(description)
        desc_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;"
        )
        layout.addWidget(desc_label)
        layout.addStretch()


class ProtocolExplorerModule(QWidget):
    """Interactive 802.11 protocol reference browser."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.current_protocol = "beacon"
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Protocol Explorer")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        self.protocol_selector = QComboBox()
        self.protocol_selector.addItems([
            "Beacon Frame",
            "EAPOL-Key Frame",
            "Authentication Frame",
            "Deauthentication Frame",
        ])
        self.protocol_selector.setFixedWidth(220)
        self.protocol_selector.currentIndexChanged.connect(
            self._change_protocol
        )
        header_layout.addWidget(self.protocol_selector)
        layout.addLayout(header_layout)

        # Protocol info header
        self.proto_type_label = QLabel(
            PROTOCOLS[self.current_protocol]["type"]
        )
        self.proto_type_label.setStyleSheet(f"""
            color: {MidnightTheme.ACCENT_CYAN};
            font-size: 12px;
            font-weight: 500;
        """)
        layout.addWidget(self.proto_type_label)

        self.proto_desc_label = QLabel(
            PROTOCOLS[self.current_protocol]["description"]
        )
        self.proto_desc_label.setWordWrap(True)
        self.proto_desc_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;"
        )
        layout.addWidget(self.proto_desc_label)

        # Fields container
        self.fields_frame = QFrame()
        self.fields_frame.setObjectName("card")
        self.fields_layout = QVBoxLayout(self.fields_frame)
        self.fields_layout.setContentsMargins(8, 12, 8, 12)
        self.fields_layout.setSpacing(2)

        # Column headers
        header_row = QFrame()
        hr_layout = QHBoxLayout(header_row)
        hr_layout.setContentsMargins(12, 6, 12, 6)
        hr_layout.setSpacing(12)

        for text, width in [("Field", 140), ("Size", 80), ("Description", 0)]:
            lbl = QLabel(text)
            lbl.setStyleSheet(f"""
                color: {MidnightTheme.TEXT_MUTED};
                font-size: 10px;
                font-weight: 600;
                text-transform: uppercase;
            """)
            if width:
                lbl.setFixedWidth(width)
            hr_layout.addWidget(lbl)
        hr_layout.addStretch()
        self.fields_layout.addWidget(header_row)

        self._render_fields()
        layout.addWidget(self.fields_frame)
        layout.addStretch()

    def _render_fields(self):
        """Render protocol field rows."""
        # Remove existing field rows (keep header)
        while self.fields_layout.count() > 1:
            item = self.fields_layout.takeAt(1)
            if item.widget():
                item.widget().deleteLater()

        protocol = PROTOCOLS[self.current_protocol]
        for name, size, desc in protocol["fields"]:
            self.fields_layout.addWidget(FieldRow(name, size, desc))

    def _change_protocol(self, index):
        """Switch displayed protocol."""
        keys = list(PROTOCOLS.keys())
        if index < len(keys):
            self.current_protocol = keys[index]
            proto = PROTOCOLS[self.current_protocol]
            self.proto_type_label.setText(proto["type"])
            self.proto_desc_label.setText(proto["description"])
            self._render_fields()
