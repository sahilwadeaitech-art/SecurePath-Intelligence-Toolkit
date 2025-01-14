"""
Educational Attack Flow Diagrams Module
Animated learning diagrams showing wireless security concepts,
authentication workflows, and protocol exchange sequences.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QPushButton, QComboBox, QTextEdit
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont

from core.themes import MidnightTheme


FLOW_DATA = {
    "wpa2_auth": {
        "title": "WPA2 Authentication Flow",
        "description": (
            "Complete WPA2-PSK authentication sequence from "
            "association to encrypted data transfer."
        ),
        "steps": [
            ("Client", "\u2192", "AP", "Probe Request", "Client discovers nearby access points"),
            ("AP", "\u2192", "Client", "Probe Response", "AP responds with capabilities and SSID"),
            ("Client", "\u2192", "AP", "Authentication Request", "Open System authentication frame"),
            ("AP", "\u2192", "Client", "Authentication Response", "AP confirms authentication"),
            ("Client", "\u2192", "AP", "Association Request", "Client requests network association"),
            ("AP", "\u2192", "Client", "Association Response", "AP assigns AID, confirms association"),
            ("AP", "\u2192", "Client", "EAPOL Key 1/4", "AP sends ANonce to begin 4-way handshake"),
            ("Client", "\u2192", "AP", "EAPOL Key 2/4", "Client sends SNonce + MIC"),
            ("AP", "\u2192", "Client", "EAPOL Key 3/4", "AP sends GTK + install signal"),
            ("Client", "\u2192", "AP", "EAPOL Key 4/4", "Client confirms key installation"),
            ("Both", "\u2194", "Both", "Encrypted Data", "Secure communication established"),
        ],
    },
    "deauth_concept": {
        "title": "Deauthentication Frame (Educational)",
        "description": (
            "Understanding how deauthentication frames work in "
            "802.11 - used for legitimate network management."
        ),
        "steps": [
            ("AP/Client", "\u2192", "Client/AP", "Deauth Frame", "Reason code included in frame"),
            ("Client", "\u2500", "AP", "Disassociation", "Client clears session keys"),
            ("Client", "\u2192", "AP", "Re-authentication", "Client must re-authenticate to reconnect"),
            ("Note", "\u2500", "\u2500", "802.11w (PMF)", "Management Frame Protection prevents spoofed deauth"),
        ],
    },
    "wpa3_sae": {
        "title": "WPA3-SAE (Dragonfly) Handshake",
        "description": (
            "Simultaneous Authentication of Equals - WPA3's "
            "improved key exchange resistant to offline attacks."
        ),
        "steps": [
            ("Client", "\u2194", "AP", "SAE Commit", "Both parties commit to password element"),
            ("Client", "\u2194", "AP", "SAE Confirm", "Both verify shared secret without revealing password"),
            ("Both", "\u2500", "Both", "PMK Derived", "Perfect forward secrecy established"),
            ("AP", "\u2192", "Client", "EAPOL 1/4", "Standard 4-way handshake begins"),
            ("Client", "\u2192", "AP", "EAPOL 2/4", "PTK generation with SAE-derived PMK"),
            ("AP", "\u2192", "Client", "EAPOL 3/4", "GTK distribution"),
            ("Client", "\u2192", "AP", "EAPOL 4/4", "Key installation confirmed"),
        ],
    },
}



class FlowStep(QFrame):
    """Visual representation of a single flow step."""

    def __init__(self, source, arrow, dest, frame_type, description):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(8)

        # Source
        src = QLabel(source)
        src.setFixedWidth(70)
        src.setAlignment(Qt.AlignmentFlag.AlignCenter)
        src.setStyleSheet(f"""
            color: {MidnightTheme.ACCENT_CYAN};
            font-size: 11px;
            font-weight: 600;
            background-color: {MidnightTheme.BG_TERTIARY};
            border-radius: 4px;
            padding: 4px;
        """)
        layout.addWidget(src)

        # Arrow
        arr = QLabel(arrow)
        arr.setFixedWidth(24)
        arr.setAlignment(Qt.AlignmentFlag.AlignCenter)
        arr.setStyleSheet(
            f"color: {MidnightTheme.TEXT_MUTED}; font-size: 14px;"
        )
        layout.addWidget(arr)

        # Destination
        dst = QLabel(dest)
        dst.setFixedWidth(70)
        dst.setAlignment(Qt.AlignmentFlag.AlignCenter)
        dst.setStyleSheet(f"""
            color: {MidnightTheme.ACCENT_PURPLE};
            font-size: 11px;
            font-weight: 600;
            background-color: {MidnightTheme.BG_TERTIARY};
            border-radius: 4px;
            padding: 4px;
        """)
        layout.addWidget(dst)

        # Frame type
        ft = QLabel(frame_type)
        ft.setFixedWidth(130)
        ft.setStyleSheet(f"""
            color: {MidnightTheme.STATUS_MONITORING};
            font-size: 12px;
            font-weight: 500;
        """)
        layout.addWidget(ft)

        # Description
        desc = QLabel(description)
        desc.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;"
        )
        layout.addWidget(desc)
        layout.addStretch()


class AttackFlowModule(QWidget):
    """Educational protocol flow visualization."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.current_flow = "wpa2_auth"
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Protocol Flow Diagrams")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        self.flow_selector = QComboBox()
        self.flow_selector.addItems([
            "WPA2 Authentication Flow",
            "Deauthentication Concept",
            "WPA3-SAE Handshake",
        ])
        self.flow_selector.setFixedWidth(240)
        self.flow_selector.currentIndexChanged.connect(self._change_flow)
        header_layout.addWidget(self.flow_selector)
        layout.addLayout(header_layout)

        # Description
        self.desc_label = QLabel(FLOW_DATA[self.current_flow]["description"])
        self.desc_label.setWordWrap(True)
        self.desc_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;"
        )
        layout.addWidget(self.desc_label)

        # Disclaimer
        disclaimer = QLabel(
            "\u26A0  Educational visualization only - demonstrates "
            "protocol concepts for learning purposes."
        )
        disclaimer.setStyleSheet(f"""
            color: {MidnightTheme.STATUS_WARNING};
            font-size: 11px;
            padding: 8px 12px;
            background-color: rgba(255, 159, 67, 0.08);
            border: 1px solid rgba(255, 159, 67, 0.2);
            border-radius: 6px;
        """)
        layout.addWidget(disclaimer)

        # Flow steps container
        self.flow_container = QFrame()
        self.flow_container.setObjectName("card")
        self.flow_layout = QVBoxLayout(self.flow_container)
        self.flow_layout.setContentsMargins(12, 12, 12, 12)
        self.flow_layout.setSpacing(4)

        self._render_flow()
        layout.addWidget(self.flow_container)
        layout.addStretch()

    def _render_flow(self):
        """Render the current flow diagram."""
        # Clear existing
        while self.flow_layout.count():
            item = self.flow_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        flow = FLOW_DATA[self.current_flow]
        for step in flow["steps"]:
            self.flow_layout.addWidget(FlowStep(*step))

    def _change_flow(self, index):
        """Switch between flow diagrams."""
        keys = list(FLOW_DATA.keys())
        if index < len(keys):
            self.current_flow = keys[index]
            self.desc_label.setText(
                FLOW_DATA[self.current_flow]["description"]
            )
            self._render_flow()
