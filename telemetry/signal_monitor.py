"""
Signal Monitor
Simulated wireless signal telemetry for educational
signal analysis and channel monitoring concepts.
"""

import random
import time
from dataclasses import dataclass
from typing import List, Dict


@dataclass
class SignalReading:
    """Single signal measurement point."""
    timestamp: float
    ssid: str
    bssid: str
    channel: int
    frequency_mhz: int
    signal_dbm: int
    noise_dbm: int
    snr_db: int


class SignalMonitor:
    """Simulated signal monitoring engine for educational use."""

    CHANNEL_FREQ_MAP = {
        1: 2412, 2: 2417, 3: 2422, 4: 2427, 5: 2432,
        6: 2437, 7: 2442, 8: 2447, 9: 2452, 10: 2457,
        11: 2462, 36: 5180, 40: 5200, 44: 5220, 48: 5240,
        52: 5260, 56: 5280, 60: 5300, 64: 5320,
        100: 5500, 104: 5520, 108: 5540, 112: 5560,
        149: 5745, 153: 5765, 157: 5785, 161: 5805,
    }

    def __init__(self):
        self.readings: List[SignalReading] = []
        self.networks: Dict[str, dict] = {}
        self._generate_environment()

    def _generate_environment(self):
        """Create a simulated RF environment."""
        network_data = [
            ("HomeNet_5G", 6, -42),
            ("OfficeWiFi", 1, -55),
            ("CafeConnect", 11, -68),
            ("GuestNetwork", 6, -72),
            ("Lab_Wireless", 36, -38),
            ("IoT_Devices", 1, -78),
            ("SecureNet_WPA3", 44, -45),
            ("FiberLink_2G", 11, -61),
        ]

        for ssid, channel, base_signal in network_data:
            bssid = ":".join(
                f"{random.randint(0, 255):02x}" for _ in range(6)
            )
            self.networks[bssid] = {
                "ssid": ssid,
                "channel": channel,
                "base_signal": base_signal,
                "frequency": self.CHANNEL_FREQ_MAP.get(channel, 2437),
            }

    def take_reading(self) -> List[SignalReading]:
        """Simulate a signal scan sweep."""
        readings = []
        timestamp = time.time()

        for bssid, info in self.networks.items():
            # Simulate signal fluctuation
            signal = info["base_signal"] + random.randint(-5, 5)
            noise = random.randint(-95, -85)
            snr = signal - noise

            reading = SignalReading(
                timestamp=timestamp,
                ssid=info["ssid"],
                bssid=bssid,
                channel=info["channel"],
                frequency_mhz=info["frequency"],
                signal_dbm=signal,
                noise_dbm=noise,
                snr_db=snr,
            )
            readings.append(reading)

        self.readings.extend(readings)
        return readings

    def get_channel_utilization(self) -> Dict[int, int]:
        """Calculate simulated channel utilization."""
        utilization = {}
        for info in self.networks.values():
            ch = info["channel"]
            utilization[ch] = utilization.get(ch, 0) + 1
        return utilization

    def get_signal_history(
        self, bssid: str, samples: int = 60
    ) -> List[int]:
        """Get signal history for a specific network."""
        history = [
            r.signal_dbm for r in self.readings
            if r.bssid == bssid
        ]
        return history[-samples:] if history else []
