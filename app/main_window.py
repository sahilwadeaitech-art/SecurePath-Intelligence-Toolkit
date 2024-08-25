"""
Main Application Window
The primary container for SecurePath Intelligence Toolkit,
housing the sidebar navigation and module content area.
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QStackedWidget, QLabel, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize
from PyQt6.QtGui import QIcon, QFont

from core.themes import MidnightTheme
from app.sidebar import SidebarNavigation
from modules.dashboard import DashboardModule
from modules.packet_stream import PacketStreamModule
from modules.handshake_lab import HandshakeLabModule
from modules.signal_scanner import SignalScannerModule
from modules.password_analyzer import PasswordAnalyzerModule
from modules.router_security import RouterSecurityModule
from modules.attack_flows import AttackFlowModule
from modules.protocol_explorer import ProtocolExplorerModule


class MainWindow(QMainWindow):
    """Primary application window with sidebar navigation."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self._setup_window()
        self._build_ui()
        self._apply_theme()

    def _setup_window(self):
        """Configure window properties."""
        self.setWindowTitle("SecurePath Intelligence Toolkit v1.4.2")
        self.setMinimumSize(
            self.config.MIN_WIDTH,
            self.config.MIN_HEIGHT
        )
        self.resize(
            self.config.DEFAULT_WIDTH,
            self.config.DEFAULT_HEIGHT
        )

    def _build_ui(self):
        """Construct the main UI layout."""
        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Initialize modules
        self.modules = {
            "dashboard": DashboardModule(self.config),
            "packet_stream": PacketStreamModule(self.config),
            "handshake_lab": HandshakeLabModule(self.config),
            "signal_scanner": SignalScannerModule(self.config),
            "password_analyzer": PasswordAnalyzerModule(self.config),
            "router_security": RouterSecurityModule(self.config),
            "attack_flows": AttackFlowModule(self.config),
            "protocol_explorer": ProtocolExplorerModule(self.config),
        }

        # Content stack
        self.content_stack = QStackedWidget()
        for module in self.modules.values():
            self.content_stack.addWidget(module)

        # Sidebar
        self.sidebar = SidebarNavigation(self._on_navigation)
        layout.addWidget(self.sidebar)

        # Main content area
        content_wrapper = QWidget()
        content_wrapper.setStyleSheet(f"background-color: {MidnightTheme.BG_PRIMARY};")
        content_layout = QVBoxLayout(content_wrapper)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.addWidget(self._build_header())
        content_layout.addWidget(self.content_stack)

        layout.addWidget(content_wrapper)

    def _build_header(self):
        """Create the top status bar."""
        header = QFrame()
        header.setFixedHeight(52)
        header.setStyleSheet(f"""
            QFrame {{
                background-color: {MidnightTheme.BG_SECONDARY};
                border-bottom: 1px solid {MidnightTheme.BORDER_SUBTLE};
            }}
        """)

        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)

        # Title
        title = QLabel("SecurePath Intelligence Toolkit")
        title.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        layout.addWidget(title)

        layout.addStretch()

        # Status indicator
        status_dot = QLabel("\u25CF")
        status_dot.setStyleSheet(f"color: {MidnightTheme.STATUS_ACTIVE}; font-size: 10px;")
        layout.addWidget(status_dot)

        status_label = QLabel("System Active")
        status_label.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;")
        layout.addWidget(status_label)

        # Version
        version = QLabel("v1.4.2")
        version.setStyleSheet(f"""
            color: {MidnightTheme.TEXT_MUTED};
            font-size: 11px;
            margin-left: 16px;
        """)
        layout.addWidget(version)

        return header

    def _on_navigation(self, module_key):
        """Handle sidebar navigation selection."""
        module_keys = list(self.modules.keys())
        if module_key in module_keys:
            index = module_keys.index(module_key)
            self.content_stack.setCurrentIndex(index)

    def _apply_theme(self):
        """Apply the midnight tactical theme."""
        self.setStyleSheet(MidnightTheme.get_stylesheet())
