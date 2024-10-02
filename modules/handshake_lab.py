"""
WPA Handshake Simulation Lab
Educational visualization of the WPA/WPA2 4-way handshake process
with step-by-step EAPOL packet flow animation.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QPushButton, QTextEdit, QProgressBar,
    QGridLayout
)
from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation
from PyQt6.QtGui import QFont

from core.themes import MidnightTheme


class HandshakeStep(QFrame):
    """Visual representation of a single handshake step."""

    def __init__(self, step_num, title, description, details):
        super().__init__()
        self.setObjectName("card")
        self.step_num = step_num
        self._active = False

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(6)

        # Header row
        header = QHBoxLayout()
        step_badge = QLabel(f"Step {step_num}")
        step_badge.setStyleSheet(f"""
            color: {MidnightTheme.ACCENT_CYAN};
            font-size: 10px;
            font-weight: 600;
            text-transform: uppercase;
        """)
        header.addWidget(step_badge)

        self.status_indicator = QLabel("\u25CB")
        self.status_indicator.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED}; font-size: 14px;")
        header.addStretch()
        header.addWidget(self.status_indicator)
        layout.addLayout(header)

        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        title_label.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        layout.addWidget(title_label)

        # Description
        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;")
        layout.addWidget(desc_label)

        # Technical details
        self.details_label = QLabel(details)
        self.details_label.setWordWrap(True)
        self.details_label.setFont(QFont("JetBrains Mono", 10))
        self.details_label.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED}; margin-top: 4px;")
        layout.addWidget(self.details_label)

    def set_active(self):
        """Activate this step visually."""
        self._active = True
        self.status_indicator.setText("\u25C9")
        self.status_indicator.setStyleSheet(f"color: {MidnightTheme.STATUS_MONITORING}; font-size: 14px;")
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {MidnightTheme.BG_ELEVATED};
                border: 1px solid {MidnightTheme.ACCENT_CYAN};
                border-radius: 12px;
            }}
        """)

    def set_complete(self):
        """Mark this step as completed."""
        self.status_indicator.setText("\u2713")
        self.status_indicator.setStyleSheet(f"color: {MidnightTheme.STATUS_ACTIVE}; font-size: 14px;")
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {MidnightTheme.BG_CARD};
                border: 1px solid {MidnightTheme.STATUS_ACTIVE};
                border-radius: 12px;
            }}
        """)

    def reset_state(self):
        """Reset to default state."""
        self._active = False
        self.status_indicator.setText("\u25CB")
        self.status_indicator.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED}; font-size: 14px;")
        self.setStyleSheet("")
        self.setObjectName("card")


class HandshakeLabModule(QWidget):
    """WPA 4-Way Handshake educational simulation."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.current_step = -1
        self.steps = []
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("WPA Handshake Simulation Lab")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        self.sim_btn = QPushButton("\u25B6  Start Simulation")
        self.sim_btn.setObjectName("primary")
        self.sim_btn.setFixedWidth(160)
        self.sim_btn.clicked.connect(self._start_simulation)
        header_layout.addWidget(self.sim_btn)

        self.reset_btn = QPushButton("\u21BB  Reset")
        self.reset_btn.setFixedWidth(100)
        self.reset_btn.clicked.connect(self._reset_simulation)
        header_layout.addWidget(self.reset_btn)

        layout.addLayout(header_layout)

        # Subtitle
        subtitle = QLabel(
            "Educational visualization of the WPA2 4-way handshake authentication process. "
            "This simulation demonstrates how a client authenticates with an access point "
            "using EAPOL key exchange frames."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;")
        layout.addWidget(subtitle)

        # Progress bar
        self.progress = QProgressBar()
        self.progress.setFixedHeight(4)
        self.progress.setTextVisible(False)
        self.progress.setValue(0)
        layout.addWidget(self.progress)

        # Handshake steps
        steps_layout = QGridLayout()
        steps_layout.setSpacing(12)

        handshake_data = [
            (
                "EAPOL Message 1/4",
                "Access Point sends ANonce to Client",
                "AP \u2192 Client: EAPOL-Key(ANonce, Replay Counter)\n"
                "PTK derivation begins on client side"
            ),
            (
                "EAPOL Message 2/4",
                "Client sends SNonce + MIC to Access Point",
                "Client \u2192 AP: EAPOL-Key(SNonce, MIC, RSN IE)\n"
                "Client proves knowledge of PMK"
            ),
            (
                "EAPOL Message 3/4",
                "AP sends GTK + MIC for verification",
                "AP \u2192 Client: EAPOL-Key(Install PTK, GTK, MIC)\n"
                "AP confirms PTK derivation successful"
            ),
            (
                "EAPOL Message 4/4",
                "Client confirms key installation",
                "Client \u2192 AP: EAPOL-Key(ACK)\n"
                "Secure communication channel established"
            ),
        ]

        for i, (title_text, desc, details) in enumerate(handshake_data):
            step = HandshakeStep(i + 1, title_text, desc, details)
            self.steps.append(step)
            steps_layout.addWidget(step, i // 2, i % 2)

        layout.addLayout(steps_layout)

        # Bottom info panels
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(16)

        # Key derivation panel
        key_frame = QFrame()
        key_frame.setObjectName("card")
        key_layout = QVBoxLayout(key_frame)
        key_layout.setContentsMargins(16, 16, 16, 16)

        key_title = QLabel("Key Derivation (Educational)")
        key_title.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        key_title.setStyleSheet(f"color: {MidnightTheme.ACCENT_CYAN};")
        key_layout.addWidget(key_title)

        key_info = QLabel(
            "PMK = PBKDF2(Passphrase, SSID, 4096, 256)\n"
            "PTK = PRF-X(PMK, ANonce, SNonce, AA, SPA)\n"
            "GTK = Group Temporal Key (broadcast/multicast)\n"
            "MIC = Message Integrity Code (HMAC-SHA1)"
        )
        key_info.setFont(QFont("JetBrains Mono", 11))
        key_info.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY};")
        key_layout.addWidget(key_info)
        key_layout.addStretch()

        bottom_layout.addWidget(key_frame)

        # Simulation log
        log_frame = QFrame()
        log_frame.setObjectName("card")
        log_layout = QVBoxLayout(log_frame)
        log_layout.setContentsMargins(16, 16, 16, 16)

        log_title = QLabel("Simulation Log")
        log_title.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        log_title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        log_layout.addWidget(log_title)

        self.sim_log = QTextEdit()
        self.sim_log.setReadOnly(True)
        self.sim_log.setFont(QFont("JetBrains Mono", 10))
        self.sim_log.setStyleSheet(f"""
            QTextEdit {{
                background-color: {MidnightTheme.BG_PRIMARY};
                border: 1px solid {MidnightTheme.BORDER_SUBTLE};
                border-radius: 6px;
            }}
        """)
        self.sim_log.setPlainText("Ready. Click 'Start Simulation' to begin.\n")
        log_layout.addWidget(self.sim_log)

        bottom_layout.addWidget(log_frame)

        layout.addLayout(bottom_layout)

    def _start_simulation(self):
        """Begin the handshake simulation sequence."""
        self._reset_simulation()
        self.sim_btn.setEnabled(False)
        self.sim_btn.setText("\u23F3  Simulating...")
        self.sim_log.setPlainText("[SIM] Starting WPA2 4-Way Handshake...\n")
        self.sim_log.append("[SIM] Client requesting association with AP\n")

        self.sim_timer = QTimer()
        self.sim_timer.timeout.connect(self._advance_step)
        self.sim_timer.start(self.config.HANDSHAKE_SIM_DELAY)

    def _advance_step(self):
        """Progress to the next handshake step."""
        # Complete previous step
        if self.current_step >= 0:
            self.steps[self.current_step].set_complete()

        self.current_step += 1

        if self.current_step >= 4:
            self.sim_timer.stop()
            self.progress.setValue(100)
            self.sim_log.append("[SIM] \u2713 Handshake completed successfully!")
            self.sim_log.append("[SIM] Secure channel established.")
            self.sim_btn.setEnabled(True)
            self.sim_btn.setText("\u25B6  Start Simulation")
            return

        # Activate current step
        self.steps[self.current_step].set_active()
        self.progress.setValue((self.current_step + 1) * 25)

        messages = [
            "[EAPOL 1/4] AP \u2192 Client: Sending ANonce (32 bytes random)",
            "[EAPOL 2/4] Client \u2192 AP: Sending SNonce + MIC verification",
            "[EAPOL 3/4] AP \u2192 Client: GTK encrypted + Install PTK",
            "[EAPOL 4/4] Client \u2192 AP: Acknowledgment sent",
        ]
        self.sim_log.append(messages[self.current_step])

    def _reset_simulation(self):
        """Reset all steps to initial state."""
        self.current_step = -1
        self.progress.setValue(0)
        for step in self.steps:
            step.reset_state()
        self.sim_log.setPlainText("Ready. Click 'Start Simulation' to begin.\n")
        self.sim_btn.setEnabled(True)
        self.sim_btn.setText("\u25B6  Start Simulation")
