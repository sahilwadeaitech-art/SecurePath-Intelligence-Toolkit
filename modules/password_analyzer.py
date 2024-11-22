"""
Password Strength Analyzer Module
Educational password analysis with entropy scoring,
brute-force estimation, and security recommendations.
"""

import math
import re
import hashlib
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QLineEdit, QPushButton, QProgressBar,
    QGridLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from core.themes import MidnightTheme



# Common weak passwords for educational checking
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123",
    "monkey", "1234567", "letmein", "trustno1", "dragon",
    "baseball", "iloveyou", "master", "sunshine", "ashley",
    "michael", "shadow", "123123", "654321", "superman",
    "admin", "admin123", "root", "toor", "password1",
    "welcome", "hello", "charlie", "donald", "login",
}


class StrengthMeter(QFrame):
    """Visual password strength indicator."""

    def __init__(self):
        super().__init__()
        self.setObjectName("card")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        self.score_label = QLabel("--")
        self.score_label.setFont(QFont("Segoe UI", 36, QFont.Weight.Bold))
        self.score_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.score_label.setStyleSheet(f"color: {MidnightTheme.TEXT_MUTED};")
        layout.addWidget(self.score_label)

        self.rating_label = QLabel("Enter a password to analyze")
        self.rating_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.rating_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;"
        )
        layout.addWidget(self.rating_label)

        self.bar = QProgressBar()
        self.bar.setFixedHeight(8)
        self.bar.setTextVisible(False)
        self.bar.setValue(0)
        layout.addWidget(self.bar)

    def update_score(self, score, rating, color):
        self.score_label.setText(f"{score}/100")
        self.score_label.setStyleSheet(f"color: {color};")
        self.rating_label.setText(rating)
        self.rating_label.setStyleSheet(f"color: {color}; font-size: 13px;")
        self.bar.setValue(score)



class PasswordAnalyzerModule(QWidget):
    """Educational password strength analysis panel."""

    def __init__(self, config):
        super().__init__()
        self.config = config
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        # Header
        title = QLabel("Password Strength Analyzer")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.DemiBold))
        title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        layout.addWidget(title)

        subtitle = QLabel(
            "Educational tool demonstrating password entropy analysis, "
            "brute-force time estimation, and security scoring."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 13px;"
        )
        layout.addWidget(subtitle)

        # Input area
        input_frame = QFrame()
        input_frame.setObjectName("card")
        input_layout = QHBoxLayout(input_frame)
        input_layout.setContentsMargins(16, 12, 16, 12)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText(
            "Enter a password to analyze..."
        )
        self.password_input.setFont(QFont("JetBrains Mono", 13))
        self.password_input.textChanged.connect(self._analyze)
        input_layout.addWidget(self.password_input)

        self.analyze_btn = QPushButton("Analyze")
        self.analyze_btn.setObjectName("primary")
        self.analyze_btn.setFixedWidth(100)
        self.analyze_btn.clicked.connect(self._analyze)
        input_layout.addWidget(self.analyze_btn)

        layout.addWidget(input_frame)


        # Results area
        results_layout = QHBoxLayout()
        results_layout.setSpacing(16)

        # Strength meter
        self.strength_meter = StrengthMeter()
        results_layout.addWidget(self.strength_meter)

        # Details panel
        details_frame = QFrame()
        details_frame.setObjectName("card")
        details_layout = QVBoxLayout(details_frame)
        details_layout.setContentsMargins(16, 16, 16, 16)
        details_layout.setSpacing(8)

        details_title = QLabel("Analysis Details")
        details_title.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        details_title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        details_layout.addWidget(details_title)

        self.detail_labels = {}
        detail_fields = [
            ("length", "Length:"),
            ("charset", "Character Set:"),
            ("entropy", "Entropy:"),
            ("crack_time", "Est. Crack Time:"),
            ("common", "Common Password:"),
            ("patterns", "Patterns Found:"),
        ]

        for key, label_text in detail_fields:
            row = QHBoxLayout()
            name = QLabel(label_text)
            name.setStyleSheet(
                f"color: {MidnightTheme.TEXT_MUTED}; font-size: 12px;"
            )
            name.setFixedWidth(120)
            row.addWidget(name)

            value = QLabel("--")
            value.setStyleSheet(
                f"color: {MidnightTheme.TEXT_PRIMARY}; font-size: 12px;"
            )
            self.detail_labels[key] = value
            row.addWidget(value)
            row.addStretch()
            details_layout.addLayout(row)

        details_layout.addStretch()
        results_layout.addWidget(details_frame)

        layout.addLayout(results_layout)


        # Recommendations panel
        rec_frame = QFrame()
        rec_frame.setObjectName("card")
        rec_layout = QVBoxLayout(rec_frame)
        rec_layout.setContentsMargins(16, 16, 16, 16)
        rec_layout.setSpacing(8)

        rec_title = QLabel("Security Recommendations")
        rec_title.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        rec_title.setStyleSheet(f"color: {MidnightTheme.TEXT_PRIMARY};")
        rec_layout.addWidget(rec_title)

        self.recommendations_label = QLabel(
            "\u2022 Use at least 12 characters\n"
            "\u2022 Mix uppercase, lowercase, numbers, symbols\n"
            "\u2022 Avoid common words and patterns\n"
            "\u2022 Use a unique password for each service\n"
            "\u2022 Consider using a passphrase approach"
        )
        self.recommendations_label.setWordWrap(True)
        self.recommendations_label.setStyleSheet(
            f"color: {MidnightTheme.TEXT_SECONDARY}; font-size: 12px; "
            f"line-height: 1.6;"
        )
        rec_layout.addWidget(self.recommendations_label)
        rec_layout.addStretch()

        layout.addWidget(rec_frame)
        layout.addStretch()

    def _analyze(self):
        """Analyze the entered password."""
        password = self.password_input.text()
        if not password:
            self.strength_meter.update_score(
                0, "Enter a password", MidnightTheme.TEXT_MUTED
            )
            for lbl in self.detail_labels.values():
                lbl.setText("--")
            return

        score, rating, color = self._calculate_score(password)
        self.strength_meter.update_score(score, rating, color)

        # Update details
        self.detail_labels["length"].setText(f"{len(password)} characters")

        charset = self._get_charset(password)
        self.detail_labels["charset"].setText(charset)

        entropy = self._calculate_entropy(password)
        self.detail_labels["entropy"].setText(f"{entropy:.1f} bits")

        crack_time = self._estimate_crack_time(entropy)
        self.detail_labels["crack_time"].setText(crack_time)

        is_common = password.lower() in COMMON_PASSWORDS
        self.detail_labels["common"].setText(
            "Yes - VULNERABLE" if is_common else "No"
        )
        if is_common:
            self.detail_labels["common"].setStyleSheet(
                f"color: {MidnightTheme.STATUS_DANGER}; font-size: 12px;"
            )
        else:
            self.detail_labels["common"].setStyleSheet(
                f"color: {MidnightTheme.STATUS_ACTIVE}; font-size: 12px;"
            )

        patterns = self._detect_patterns(password)
        self.detail_labels["patterns"].setText(patterns or "None detected")


    def _calculate_score(self, password):
        """Calculate overall password strength score."""
        score = 0
        length = len(password)

        # Length scoring
        score += min(length * 4, 40)

        # Character variety
        if re.search(r"[a-z]", password):
            score += 10
        if re.search(r"[A-Z]", password):
            score += 10
        if re.search(r"\d", password):
            score += 10
        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            score += 15

        # Deductions
        if password.lower() in COMMON_PASSWORDS:
            score = max(5, score - 50)
        if re.match(r"^[a-z]+$", password) or re.match(r"^\d+$", password):
            score = max(10, score - 20)

        score = min(100, max(0, score))

        if score >= 80:
            return score, "Strong", MidnightTheme.STATUS_ACTIVE
        elif score >= 60:
            return score, "Moderate", MidnightTheme.ACCENT_CYAN
        elif score >= 40:
            return score, "Weak", MidnightTheme.STATUS_WARNING
        else:
            return score, "Very Weak", MidnightTheme.STATUS_DANGER

    def _get_charset(self, password):
        """Determine the character set used."""
        sets = []
        if re.search(r"[a-z]", password):
            sets.append("lowercase")
        if re.search(r"[A-Z]", password):
            sets.append("uppercase")
        if re.search(r"\d", password):
            sets.append("digits")
        if re.search(r"[^a-zA-Z0-9]", password):
            sets.append("symbols")
        return " + ".join(sets) if sets else "unknown"

    def _calculate_entropy(self, password):
        """Calculate password entropy in bits."""
        charset_size = 0
        if re.search(r"[a-z]", password):
            charset_size += 26
        if re.search(r"[A-Z]", password):
            charset_size += 26
        if re.search(r"\d", password):
            charset_size += 10
        if re.search(r"[^a-zA-Z0-9]", password):
            charset_size += 32

        if charset_size == 0:
            return 0.0
        return len(password) * math.log2(charset_size)

    def _estimate_crack_time(self, entropy):
        """Estimate brute-force cracking time."""
        guesses_per_sec = 10_000_000_000  # 10B guesses/sec (GPU)
        total_combinations = 2 ** entropy
        seconds = total_combinations / guesses_per_sec

        if seconds < 1:
            return "Instant"
        elif seconds < 60:
            return f"{seconds:.0f} seconds"
        elif seconds < 3600:
            return f"{seconds/60:.0f} minutes"
        elif seconds < 86400:
            return f"{seconds/3600:.1f} hours"
        elif seconds < 31536000:
            return f"{seconds/86400:.0f} days"
        elif seconds < 31536000 * 1000:
            return f"{seconds/31536000:.0f} years"
        else:
            return "Centuries+"

    def _detect_patterns(self, password):
        """Detect common password patterns."""
        patterns = []
        if re.search(r"(.)\1{2,}", password):
            patterns.append("repeated chars")
        if re.search(r"(012|123|234|345|456|567|678|789)", password):
            patterns.append("sequential numbers")
        if re.search(r"(abc|bcd|cde|def|xyz)", password.lower()):
            patterns.append("sequential letters")
        if re.search(r"^[a-z]+\d+$", password.lower()):
            patterns.append("word+number")
        return ", ".join(patterns) if patterns else ""
