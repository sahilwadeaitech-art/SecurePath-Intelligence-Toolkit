"""App configuration and defaults."""

import os
import yaml
from pathlib import Path


class AppConfig:
    """Global app settings. User overrides loaded from ~/.securepath/config.yaml."""

    APP_NAME = "SecurePath Intelligence Toolkit"
    VERSION = "1.4.2"
    AUTHOR = "Sahil Wade"
    BUILD_DATE = "2025-03-15"

    # Window defaults
    DEFAULT_WIDTH = 1440
    DEFAULT_HEIGHT = 900
    MIN_WIDTH = 1200
    MIN_HEIGHT = 700

    # Theme settings
    THEME = "midnight"
    ACCENT_COLOR = "#00D4FF"
    ACCENT_SECONDARY = "#6C63FF"
    WARNING_COLOR = "#FF9F43"
    DANGER_COLOR = "#FF6B6B"
    SUCCESS_COLOR = "#2ED573"

    # Animation settings
    ANIMATION_DURATION = 300
    PACKET_STREAM_RATE = 50  # ms between simulated packets
    TELEMETRY_REFRESH = 1000  # ms

    # Simulation defaults
    MAX_SIMULATED_NETWORKS = 24
    HANDSHAKE_SIM_DELAY = 800  # ms per step
    SIGNAL_UPDATE_INTERVAL = 500  # ms

    def __init__(self):
        self._user_config = {}
        self._config_path = Path.home() / ".securepath" / "config.yaml"
        self._load_user_config()

    def _load_user_config(self):
        """Try loading user config overrides from disk."""
        if self._config_path.exists():
            try:
                with open(self._config_path, 'r') as f:
                    self._user_config = yaml.safe_load(f) or {}
            except Exception:
                self._user_config = {}

    def get(self, key, default=None):
        """Get a config value (user override takes precedence)."""
        return self._user_config.get(key, getattr(self, key, default))

    def save_user_config(self):
        """Write user config to disk."""
        self._config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self._config_path, 'w') as f:
            yaml.dump(self._user_config, f, default_flow_style=False)
