"""
Router Security Checklist Module
Educational router configuration security assessment
with scoring, recommendations, and best practices.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QPushButton, QProgressBar, QScrollArea,
    QGridLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from core.themes import MidnightTheme


class ChecklistItem(QFrame):
    """Individual security checklist item."""

    def __init__(self, title, description, status, severity):
        super().__init__()
        self.setObjectName("card")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(12)

        # Status icon
        icons = {"pass": "\u2713", "warn": "\u26A0", "fail": "\u2717"}
        colors = {
            "pass": MidnightTheme.STATUS_ACTIVE,
            "warn": MidnightTheme.STATUS_WARNING,
            "fail": MidnightTheme.STATUS_DANGER,
        }
        icon_label = QLabel(icons.get(status, "\u25CB"))
        icon_label.setFont(QFont("Segoe UI", 16))
        icon_label.setStyleSheet(f"color: {colors.get(status)};")
        icon_label.setFixedWidth(30)
        layout.addWidget(icon_label)

        # Content
        content = QVBoxLayout()
        content.setSpacing(2)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_PRIMARY}; "
            f"font-size: 13px; font-weight: 500;"
        )
        content.addWidget(title_label)

        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 11px;"
        )
        content.addWidget(desc_label)
        layout.addLayout(content)

        layout.addStretch()

        # Severity badge
        sev_colors = {
            "critical": MidnightTheme.STATUS_DANGER,
            "high": MidnightTheme.STATUS_WARNING,
            "medium": MidnightTheme.ACCENT_CYAN,
            "low": MidnightTheme.TEXT_MUTED,
        }
        sev_label = QLabel(severity.upper())
        sev_label.setStyleSheet(f"""
            color: {sev_colors.get(severity, MidnightTheme.TEXT_MUTED)};
            font-size: 10px;
            font-weight: 600;
            padding: 3px 8px;
            border: 1px solid {sev_colors.get(severity, MidnightTheme.TEXT_MUTED)};
            border-radius: 4px;
        """)
        layout.addWidget(sev_label)



class RouterSecurityModule(QWidget):
    """Router security assessment and checklist panel."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Router Security Assessment")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        scan_btn = QPushButton("\u26BF  Run Assessment")
        scan_btn.setObjectName("primary")
        scan_btn.setFixedWidth(160)
        header_layout.addWidget(scan_btn)
        layout.addLayout(header_layout)

        subtitle = QLabel(
            "Educational security configuration checklist for wireless "
            "router hardening. Reviews common misconfigurations and "
            "provides actionable recommendations."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;"
        )
        layout.addWidget(subtitle)

        # Score overview
        score_layout = QHBoxLayout()
        score_layout.setSpacing(16)

        score_frame = QFrame()
        score_frame.setObjectName("card")
        sf_layout = QVBoxLayout(score_frame)
        sf_layout.setContentsMargins(20, 16, 20, 16)
        sf_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        score_val = QLabel("94")
        score_val.setFont(QFont("Segoe UI", 42, QFont.Weight.Bold))
        score_val.setStyleSheet(f"color: {MidnightTheme.STATUS_ACTIVE};")
        score_val.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sf_layout.addWidget(score_val)

        score_sub = QLabel("Security Score")
        score_sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        score_sub.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px;"
        )
        sf_layout.addWidget(score_sub)
        score_layout.addWidget(score_frame)

        # Stats summary
        stats_frame = QFrame()
        stats_frame.setObjectName("card")
        st_layout = QGridLayout(stats_frame)
        st_layout.setContentsMargins(20, 16, 20, 16)
        st_layout.setSpacing(12)

        stats = [
            ("Passed", "11", MidnightTheme.STATUS_ACTIVE),
            ("Warnings", "2", MidnightTheme.STATUS_WARNING),
            ("Failed", "1", MidnightTheme.STATUS_DANGER),
            ("Total Checks", "14", MidnightTheme.ACCENT_CYAN),
        ]
        for i, (name, val, color) in enumerate(stats):
            v = QLabel(val)
            v.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
            v.setStyleSheet(f"color: {color};")
            st_layout.addWidget(v, 0, i, Qt.AlignmentFlag.AlignCenter)

            n = QLabel(name)
            n.setStyleSheet(
                f"color: {MidnightTheme.TEXT_MUTED}; font-size: 11px;"
            )
            st_layout.addWidget(n, 1, i, Qt.AlignmentFlag.AlignCenter)

        score_layout.addWidget(stats_frame, stretch=2)
        layout.addLayout(score_layout)


        # Checklist items
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background: transparent;
            }}
        """)

        checklist_widget = QWidget()
        checklist_layout = QVBoxLayout(checklist_widget)
        checklist_layout.setContentsMargins(0, 0, 0, 0)
        checklist_layout.setSpacing(8)

        checks = [
            ("WPA3 Encryption Enabled", "Router uses WPA3-Personal for maximum wireless security", "pass", "critical"),
            ("Strong Admin Password", "Admin panel password meets complexity requirements (12+ chars)", "pass", "critical"),
            ("SSID Broadcast Control", "SSID broadcasting configured appropriately for environment", "pass", "medium"),
            ("Firmware Up to Date", "Router firmware is current with latest security patches", "pass", "high"),
            ("WPS Disabled", "Wi-Fi Protected Setup is disabled to prevent PIN attacks", "pass", "high"),
            ("Remote Management Off", "Remote admin access disabled to prevent external attacks", "pass", "high"),
            ("Guest Network Isolated", "Guest network properly segmented from main network", "pass", "medium"),
            ("MAC Filtering Awareness", "Understand MAC filtering limitations (not a security measure)", "pass", "low"),
            ("DNS Configuration", "Custom DNS configured (DoH/DoT for privacy)", "warn", "medium"),
            ("UPnP Disabled", "Universal Plug and Play disabled to reduce attack surface", "pass", "high"),
            ("Default Credentials Changed", "Factory default username/password have been changed", "pass", "critical"),
            ("Channel Width Optimization", "Optimal channel width for security/performance balance", "warn", "low"),
            ("Firewall Rules Active", "Built-in firewall enabled with appropriate ruleset", "pass", "high"),
            ("Legacy Protocol Support", "WEP and WPA1 support disabled on the access point", "fail", "critical"),
        ]

        for title_text, desc, status, severity in checks:
            checklist_layout.addWidget(
                ChecklistItem(title_text, desc, status, severity)
            )

        checklist_layout.addStretch()
        scroll.setWidget(checklist_widget)
        layout.addWidget(scroll)
