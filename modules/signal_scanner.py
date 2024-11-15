"""
Signal Scanner Dashboard
Simulated wireless environment scanner with channel visualization,
signal strength monitoring, and network topology display.
"""

import random
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QColor

from core.themes import MidnightTheme


class SimulatedNetwork:
    """Represents a simulated wireless network for educational display."""

    SSID_POOL = [
        "HomeNet_5G", "OfficeWiFi", "CafeConnect", "GuestNetwork",
        "Lab_Wireless", "IoT_Devices", "SecureNet_WPA3", "FiberLink_2G",
        "SmartHome_Hub", "University_Edu", "Airport_Free", "Hotel_Premium",
        "MeshNode_01", "DevLab_Private", "Conference_5G", "Library_Public",
        "Clinic_Secure", "Studio_Media", "Warehouse_IoT", "Research_Net",
        "TestBench_01", "Neighbor_WiFi", "PrintServer", "BackupLink",
    ]

    SECURITY_TYPES = [
        ("WPA3-Personal", MidnightTheme.STATUS_ACTIVE),
        ("WPA2-PSK", MidnightTheme.ACCENT_CYAN),
        ("WPA2-Enterprise", MidnightTheme.ACCENT_BLUE),
        ("WPA-PSK", MidnightTheme.STATUS_WARNING),
        ("WEP", MidnightTheme.STATUS_DANGER),
        ("Open", MidnightTheme.STATUS_DANGER),
    ]

    @classmethod
    def generate_batch(cls, count=18):
        """Generate a batch of simulated networks."""
        networks = []
        used_ssids = set()

        for _ in range(count):
            ssid = random.choice(cls.SSID_POOL)
            while ssid in used_ssids:
                ssid = random.choice(cls.SSID_POOL)
            used_ssids.add(ssid)

            security, color = random.choices(
                cls.SECURITY_TYPES,
                weights=[15, 40, 15, 10, 5, 5]
            )[0]

            networks.append({
                "ssid": ssid,
                "bssid": ":".join(f"{random.randint(0,255):02x}" for _ in range(6)),
                "channel": random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 36, 40, 44, 48]),
                "signal": random.randint(-82, -25),
                "security": security,
                "color": color,
                "vendor": random.choice([
                    "TP-Link", "Netgear", "Cisco", "Ubiquiti",
                    "ASUS", "Aruba", "Meraki", "D-Link"
                ]),
            })

        return sorted(networks, key=lambda x: x["signal"], reverse=True)


class SignalScannerModule(QWidget):
    """Wireless signal scanner simulation dashboard."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.is_scanning = False
        self.networks = SimulatedNetwork.generate_batch(18)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        header_layout = QHBoxLayout()
        title = QLabel("Signal Scanner")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        header_layout.addWidget(title)
        header_layout.addStretch()

        self.scan_btn = QPushButton("\u25CE  Start Scan")
        self.scan_btn.setObjectName("primary")
        self.scan_btn.setFixedWidth(140)
        self.scan_btn.clicked.connect(self._toggle_scan)
        header_layout.addWidget(self.scan_btn)

        layout.addLayout(header_layout)

        subtitle = QLabel(
            "Simulated wireless environment scanner - demonstrates signal analysis "
            "and network discovery concepts for educational purposes."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;")
        layout.addWidget(subtitle)

        # Stats row
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(16)

        stats_data = [
            ("Networks Found", str(len(self.networks)), MidnightTheme.ACCENT_CYAN),
            ("2.4 GHz", str(sum(1 for n in self.networks if n["channel"] <= 14)), MidnightTheme.ACCENT_BLUE),
            ("5 GHz", str(sum(1 for n in self.networks if n["channel"] > 14)), MidnightTheme.ACCENT_PURPLE),
            ("Secure (WPA2+)", str(sum(1 for n in self.networks if "WPA2" in n["security"] or "WPA3" in n["security"])), MidnightTheme.STATUS_ACTIVE),
            ("Weak/Open", str(sum(1 for n in self.networks if n["security"] in ("WEP", "Open", "WPA-PSK"))), MidnightTheme.STATUS_DANGER),
        ]

        for label_text, value, color in stats_data:
            stat_frame = QFrame()
            stat_frame.setObjectName("card")
            stat_layout = QVBoxLayout(stat_frame)
            stat_layout.setContentsMargins(14, 10, 14, 10)
            stat_layout.setSpacing(2)

            val = QLabel(value)
            val.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
            val.setStyleSheet(f"color: {color};")
            stat_layout.addWidget(val)

            lbl = QLabel(label_text)
            lbl.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED}; font-size: 11px;")
            stat_layout.addWidget(lbl)

            stats_layout.addWidget(stat_frame)

        layout.addLayout(stats_layout)

        # Network table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "SSID", "BSSID", "Channel", "Signal", "Security", "Vendor", "Status"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setAlternatingRowColors(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {MidnightTheme.BG_SECONDARY};
                border: 1px solid {MidnightTheme.BORDER_SUBTLE};
                border-radius: 8px;
                gridline-color: {MidnightTheme.BORDER_SUBTLE};
            }}
            QTableWidget::item {{
                padding: 6px 10px;
                border-bottom: 1px solid {MidnightTheme.BORDER_SUBTLE};
            }}
            QTableWidget::item:selected {{
                background-color: {MidnightTheme.BG_ELEVATED};
            }}
            QHeaderView::section {{
                background-color: {MidnightTheme.BG_TERTIARY};
                color: {MidnightTheme.TEXT_SECONDARY};
                border: none;
                border-bottom: 1px solid {MidnightTheme.BORDER_SUBTLE};
                padding: 8px 10px;
                font-size: 11px;
                font-weight: 600;
                text-transform: uppercase;
            }}
        """)

        self._populate_table()
        layout.addWidget(self.table)

    def _populate_table(self):
        """Fill the table with simulated network data."""
        self.table.setRowCount(len(self.networks))

        for row, net in enumerate(self.networks):
            # SSID
            ssid_item = QTableWidgetItem(net["ssid"])
            ssid_item.setForeground(QColor(MidnightTheme.TEXT_PRIMARY))
            self.table.setItem(row, 0, ssid_item)

            # BSSID
            bssid_item = QTableWidgetItem(net["bssid"])
            bssid_item.setForeground(QColor(MidnightTheme.TEXT_MUTED))
            self.table.setItem(row, 1, bssid_item)

            # Channel
            ch_item = QTableWidgetItem(str(net["channel"]))
            ch_item.setForeground(QColor(MidnightTheme.TEXT_SECONDARY))
            ch_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 2, ch_item)

            # Signal
            sig_text = f"{net['signal']} dBm"
            sig_item = QTableWidgetItem(sig_text)
            if net["signal"] > -50:
                sig_item.setForeground(QColor(MidnightTheme.STATUS_ACTIVE))
            elif net["signal"] > -70:
                sig_item.setForeground(QColor(MidnightTheme.STATUS_WARNING))
            else:
                sig_item.setForeground(QColor(MidnightTheme.STATUS_DANGER))
            sig_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 3, sig_item)

            # Security
            sec_item = QTableWidgetItem(net["security"])
            sec_item.setForeground(QColor(net["color"]))
            self.table.setItem(row, 4, sec_item)

            # Vendor
            vendor_item = QTableWidgetItem(net["vendor"])
            vendor_item.setForeground(QColor(MidnightTheme.TEXT_SECONDARY))
            self.table.setItem(row, 5, vendor_item)

            # Status
            status_item = QTableWidgetItem("\u25CF Active")
            status_item.setForeground(QColor(MidnightTheme.STATUS_ACTIVE))
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 6, status_item)

    def _toggle_scan(self):
        """Toggle scanning animation."""
        if self.is_scanning:
            self.is_scanning = False
            self.scan_timer.stop()
            self.scan_btn.setText("\u25CE  Start Scan")
        else:
            self.is_scanning = True
            self.scan_btn.setText("\u25A0  Stop Scan")
            self.scan_timer = QTimer()
            self.scan_timer.timeout.connect(self._refresh_signals)
            self.scan_timer.start(self.config.SIGNAL_UPDATE_INTERVAL)

    def _refresh_signals(self):
        """Simulate signal fluctuation."""
        for row in range(self.table.rowCount()):
            current = self.networks[row]["signal"]
            delta = random.randint(-3, 3)
            new_signal = max(-90, min(-20, current + delta))
            self.networks[row]["signal"] = new_signal

            sig_item = QTableWidgetItem(f"{new_signal} dBm")
            if new_signal > -50:
                sig_item.setForeground(QColor(MidnightTheme.STATUS_ACTIVE))
            elif new_signal > -70:
                sig_item.setForeground(QColor(MidnightTheme.STATUS_WARNING))
            else:
                sig_item.setForeground(QColor(MidnightTheme.STATUS_DANGER))
            sig_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 3, sig_item)
