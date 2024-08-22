"""
Theme Engine
Provides the midnight tactical theme system for the application UI.
"""


class MidnightTheme:
    """Ultra-dark tactical theme with cyan/blue accent system."""

    # Primary backgrounds
    BG_PRIMARY = "#0A0E1A"
    BG_SECONDARY = "#0F1529"
    BG_TERTIARY = "#141B33"
    BG_CARD = "#1A2142"
    BG_ELEVATED = "#1E2748"

    # Sidebar
    SIDEBAR_BG = "#080C16"
    SIDEBAR_HOVER = "#141B33"
    SIDEBAR_ACTIVE = "#1A2142"

    # Text
    TEXT_PRIMARY = "#E8ECF4"
    TEXT_SECONDARY = "#8B95A8"
    TEXT_MUTED = "#5A6478"
    TEXT_ACCENT = "#00D4FF"

    # Accent colors
    ACCENT_CYAN = "#00D4FF"
    ACCENT_BLUE = "#4A9EFF"
    ACCENT_PURPLE = "#6C63FF"
    ACCENT_TEAL = "#00BFA6"

    # Status colors
    STATUS_ACTIVE = "#2ED573"
    STATUS_WARNING = "#FF9F43"
    STATUS_DANGER = "#FF6B6B"
    STATUS_MONITORING = "#00D4FF"

    # Borders and separators
    BORDER_SUBTLE = "#1E2748"
    BORDER_ACTIVE = "#2A3558"
    GLOW_CYAN = "rgba(0, 212, 255, 0.15)"
    GLOW_PURPLE = "rgba(108, 99, 255, 0.12)"

    @classmethod
    def get_stylesheet(cls):
        """Generate the complete application stylesheet."""
        return f"""
        /* ═══════════════════════════════════════════
           SecurePath Intelligence Toolkit
           Midnight Tactical Theme v1.4
           ═══════════════════════════════════════════ */

        QMainWindow {{
            background-color: {cls.BG_PRIMARY};
        }}

        QWidget {{
            color: {cls.TEXT_PRIMARY};
            font-family: 'Segoe UI', 'Inter', sans-serif;
        }}

        /* ─── Scrollbar Styling ─── */
        QScrollBar:vertical {{
            background: {cls.BG_SECONDARY};
            width: 8px;
            margin: 0;
            border-radius: 4px;
        }}
        QScrollBar::handle:vertical {{
            background: {cls.BORDER_ACTIVE};
            border-radius: 4px;
            min-height: 30px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {cls.ACCENT_CYAN};
        }}
        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {{
            height: 0;
        }}

        /* ─── Card Panels ─── */
        QFrame#card {{
            background-color: {cls.BG_CARD};
            border: 1px solid {cls.BORDER_SUBTLE};
            border-radius: 12px;
            padding: 16px;
        }}
        QFrame#card:hover {{
            border-color: {cls.ACCENT_CYAN};
            background-color: {cls.BG_ELEVATED};
        }}

        /* ─── Labels ─── */
        QLabel {{
            color: {cls.TEXT_PRIMARY};
        }}
        QLabel#title {{
            font-size: 18px;
            font-weight: 600;
            color: {cls.TEXT_PRIMARY};
        }}
        QLabel#subtitle {{
            font-size: 13px;
            color: {cls.TEXT_SECONDARY};
        }}
        QLabel#accent {{
            color: {cls.ACCENT_CYAN};
            font-weight: 500;
        }}

        /* ─── Buttons ─── */
        QPushButton {{
            background-color: {cls.BG_ELEVATED};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER_ACTIVE};
            border-radius: 8px;
            padding: 10px 20px;
            font-size: 13px;
            font-weight: 500;
        }}
        QPushButton:hover {{
            background-color: {cls.ACCENT_CYAN};
            color: {cls.BG_PRIMARY};
            border-color: {cls.ACCENT_CYAN};
        }}
        QPushButton:pressed {{
            background-color: {cls.ACCENT_BLUE};
        }}
        QPushButton#primary {{
            background-color: {cls.ACCENT_CYAN};
            color: {cls.BG_PRIMARY};
            border: none;
            font-weight: 600;
        }}
        QPushButton#primary:hover {{
            background-color: {cls.ACCENT_BLUE};
            color: white;
        }}

        /* ─── Line Edits ─── */
        QLineEdit {{
            background-color: {cls.BG_SECONDARY};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER_SUBTLE};
            border-radius: 8px;
            padding: 10px 14px;
            font-size: 13px;
        }}
        QLineEdit:focus {{
            border-color: {cls.ACCENT_CYAN};
        }}

        /* ─── Progress Bar ─── */
        QProgressBar {{
            background-color: {cls.BG_SECONDARY};
            border: none;
            border-radius: 6px;
            height: 10px;
            text-align: center;
            color: transparent;
        }}
        QProgressBar::chunk {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {cls.ACCENT_CYAN}, stop:1 {cls.ACCENT_PURPLE});
            border-radius: 6px;
        }}

        /* ─── Tab Widget ─── */
        QTabWidget::pane {{
            background-color: {cls.BG_SECONDARY};
            border: 1px solid {cls.BORDER_SUBTLE};
            border-radius: 8px;
        }}
        QTabBar::tab {{
            background-color: {cls.BG_TERTIARY};
            color: {cls.TEXT_SECONDARY};
            padding: 10px 20px;
            margin-right: 2px;
            border-top-left-radius: 8px;
            border-top-right-radius: 8px;
        }}
        QTabBar::tab:selected {{
            background-color: {cls.BG_CARD};
            color: {cls.ACCENT_CYAN};
        }}

        /* ─── Combo Box ─── */
        QComboBox {{
            background-color: {cls.BG_SECONDARY};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER_SUBTLE};
            border-radius: 8px;
            padding: 8px 12px;
        }}
        QComboBox:hover {{
            border-color: {cls.ACCENT_CYAN};
        }}
        QComboBox::drop-down {{
            border: none;
            width: 30px;
        }}

        /* ─── Text Browser / Terminal ─── */
        QTextBrowser, QTextEdit {{
            background-color: {cls.BG_PRIMARY};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.BORDER_SUBTLE};
            border-radius: 8px;
            padding: 12px;
            font-family: 'JetBrains Mono', 'Consolas', monospace;
            font-size: 12px;
        }}

        /* ─── Group Box ─── */
        QGroupBox {{
            background-color: {cls.BG_CARD};
            border: 1px solid {cls.BORDER_SUBTLE};
            border-radius: 10px;
            margin-top: 10px;
            padding-top: 20px;
            font-weight: 500;
        }}
        QGroupBox::title {{
            color: {cls.ACCENT_CYAN};
            subcontrol-origin: margin;
            left: 16px;
            padding: 0 8px;
        }}

        /* ─── Tooltips ─── */
        QToolTip {{
            background-color: {cls.BG_ELEVATED};
            color: {cls.TEXT_PRIMARY};
            border: 1px solid {cls.ACCENT_CYAN};
            border-radius: 6px;
            padding: 6px 10px;
            font-size: 12px;
        }}
        """
