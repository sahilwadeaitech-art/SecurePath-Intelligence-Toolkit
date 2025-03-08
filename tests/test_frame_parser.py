"""
Tests for Frame Parser
Validates 802.11 frame control parsing and MAC formatting.
"""

import sys
import struct
sys.path.insert(0, '.')

from packet_engine.frame_parser import parse_frame_control, format_mac


def test_parse_beacon_frame_control():
    """Beacon frame: Type=0 (Management), Subtype=8."""
    # Frame control for beacon: 0x0080
    fc_bytes = struct.pack("<H", 0x0080)
    result = parse_frame_control(fc_bytes)

    assert result["protocol_version"] == 0
    assert result["type"] == 0  # Management
    assert result["subtype"] == 8  # Beacon


def test_parse_data_frame_control():
    """Data frame: Type=2, Subtype=0."""
    # Frame control: type=2 (bits 2-3), subtype=0 (bits 4-7)
    # 0b00001000 = 0x08 in first byte
    fc_bytes = struct.pack("<H", 0x0008)
    result = parse_frame_control(fc_bytes)

    assert result["type"] == 2  # Data
    assert result["subtype"] == 0


def test_parse_protected_frame():
    """Protected frame flag should be detected."""
    # Set bit 14 (protected frame)
    fc_bytes = struct.pack("<H", 0x4080)  # Beacon + protected
    result = parse_frame_control(fc_bytes)

    assert result["protected"] is True


def test_format_mac_address():
    """MAC bytes should format correctly."""
    mac_bytes = bytes([0xAA, 0xBB, 0xCC, 0x11, 0x22, 0x33])
    result = format_mac(mac_bytes)
    assert result == "aa:bb:cc:11:22:33"


def test_format_mac_broadcast():
    """Broadcast MAC should format correctly."""
    mac_bytes = bytes([0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF])
    result = format_mac(mac_bytes)
    assert result == "ff:ff:ff:ff:ff:ff"


if __name__ == "__main__":
    test_parse_beacon_frame_control()
    test_parse_data_frame_control()
    test_parse_protected_frame()
    test_format_mac_address()
    test_format_mac_broadcast()
    print("All frame parser tests passed.")
