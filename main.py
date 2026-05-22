#!/usr/bin/env python3
"""
SecurePath Intelligence Toolkit - main entry point.
"""

import sys
import os

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QFontDatabase

from app.main_window import MainWindow
from core.config import AppConfig
from core.logger import setup_logger


def main():
    """Boot up the app."""
    logger = setup_logger()
    logger.info("Starting SecurePath Intelligence Toolkit v1.4.2")

    # High DPI support
    os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "1"

    app = QApplication(sys.argv)
    app.setApplicationName("SecurePath Intelligence Toolkit")
    app.setApplicationVersion("1.4.2")
    app.setOrganizationName("Sahil Wade")

    # Load configuration
    config = AppConfig()

    # Set application-wide font
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    # Create and show main window
    window = MainWindow(config)
    window.show()

    logger.info("Application window initialized successfully")

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
