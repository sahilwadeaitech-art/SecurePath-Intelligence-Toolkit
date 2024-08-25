"""
Sidebar Navigation
Provides the primary navigation interface with animated
selection states and module switching.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QFrame, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QFont, QIcon

from core.themes import MidnightTheme


class NavButton(QPushButton):
    """Custom navigation button with active state."""

    def __init__(self, text, icon_text, key, parent=None):
        super().__init__(parent)
        self.key = key
        self.setText(f"  {icon_text}  {text}")
        self.setFixedHeight(44)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setCheckable(True)
        self._apply_style(False)

    def _apply_style(self, active):
        """Apply visual style based on state."""
        if active:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {MidnightTheme.SIDEBAR_ACTIVE};
                    color: {MidnightTheme.ACCENT_CYAN};
                    border: none;
                    border-left: 3px solid {MidnightTheme.ACCENT_CYAN};
                    border-radius: 0px;
                    text-align: left;
                    padding-left: 16px;
                    font-size: 13px;
                    font-weight: 500;
                }}
            """)
        else:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: transparent;
                    color: {MidnightTheme.TEXT_SECONDARY};
                    border: none;
                    border-left: 3px solid transparent;
                    border-radius: 0px;
                    text-align: left;
                    padding-left: 16px;
                    font-size: 13px;
                    font-weight: 400;
                }}
                QPushButton:hover {{
                    background-color: {MidnightTheme.SIDEBAR_HOVER};
                    color: {MidnightTheme.TEXT_PRIMARY};
                }}
            """)

    def set_active(self, active):
        """Set the active state."""
        self.setChecked(active)
        self._apply_style(active)


class SidebarNavigation(QWidget):
    """Primary sidebar navigation panel."""

    def __init__(self, on_navigate):
        super().__init__()
        self.on_navigate = on_navigate
        self.buttons = []
        self._build_ui()
        self.setFixedWidth(240)

    def _build_ui(self):
        """Construct sidebar layout."""
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {MidnightTheme.SIDEBAR_BG};
                border-right: 1px solid {MidnightTheme.BORDER_SUBTLE};
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Logo area
        logo_frame = QFrame()
        logo_frame.setFixedHeight(64)
        logo_frame.setStyleSheet(f"""
            QFrame {{
                border-bottom: 1px solid {MidnightTheme.BORDER_SUBTLE};
                background-color: {MidnightTheme.SIDEBAR_BG};
            }}
        """)
        logo_layout = QVBoxLayout(logo_frame)
        logo_layout.setContentsMargins(20, 12, 20, 12)

        logo_label = QLabel("\u26A1 SecurePath")
        logo_label.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        logo_label.setStyleSheet(f"color: {MidnightTheme.ACCENT_CYAN}; border: none;")
        logo_layout.addWidget(logo_label)

        layout.addWidget(logo_frame)

        # Section label
        section_label = QLabel("  MODULES")
        section_label.setFixedHeight(36)
        section_label.setStyleSheet(f"""
            color: {MidnightTheme.TEXT_MUTED};
            font-size: 10px;
            font-weight: 600;
            letter-spacing: 1px;
            padding-left: 20px;
            padding-top: 16px;
            border: none;
        """)
        layout.addWidget(section_label)

        # Navigation items
        nav_items = [
            ("Dashboard", "\u25A6", "dashboard"),
            ("Packet Stream", "\u25CE", "packet_stream"),
            ("Handshake Lab", "\u21C4", "handshake_lab"),
            ("Signal Scanner", "\u25C9", "signal_scanner"),
            ("Password Analyzer", "\u26BF", "password_analyzer"),
            ("Router Security", "\u26D4", "router_security"),
            ("Attack Flows", "\u2B82", "attack_flows"),
            ("Protocol Explorer", "\u29BF", "protocol_explorer"),
        ]

        for text, icon, key in nav_items:
            btn = NavButton(text, icon, key)
            btn.clicked.connect(lambda checked, k=key: self._navigate(k))
            self.buttons.append(btn)
            layout.addWidget(btn)

        layout.addStretch()

        # Footer
        footer = QLabel("  Developed by Sahil Wade")
        footer.setStyleSheet(f"""
            color: {MidnightTheme.TEXT_MUTED};
            font-size: 10px;
            padding: 16px;
            border: none;
        """)
        layout.addWidget(footer)

        # Set first button active
        if self.buttons:
            self.buttons[0].set_active(True)

    def _navigate(self, key):
        """Handle navigation click."""
        for btn in self.buttons:
            btn.set_active(btn.key == key)
        self.on_navigate(key)
