"""
Frame Parser
Educational 802.11 frame parsing utilities for
simulated packet analysis and visualization.
"""

import struct
from dataclasses import dataclass
from enum import IntEnum
from typing import Optional


class FrameType(IntEnum):
    """IEEE 802.11 frame types."""
    MANAGEMENT = 0
    CONTROL = 1
    DATA = 2


class ManagementSubtype(IntEnum):
    """Management frame subtypes."""
    ASSOCIATION_REQ = 0
    ASSOCIATION_RESP = 1
    REASSOCIATION_REQ = 2
    REASSOCIATION_RESP = 3
    PROBE_REQ = 4
    PROBE_RESP = 5
    BEACON = 8
    ATIM = 9
    DISASSOCIATION = 10
    AUTHENTICATION = 11
    DEAUTHENTICATION = 12
    ACTION = 13


@dataclass
class ParsedFrame:
    """Represents a parsed 802.11 frame for educational display."""
    frame_type: FrameType
    subtype: int
    to_ds: bool
    from_ds: bool
    duration: int
    address1: str
    address2: str
    address3: str
    sequence_number: int
    fragment_number: int
    payload_length: int

    @property
    def type_name(self) -> str:
        """Human-readable frame type."""
        names = {
            FrameType.MANAGEMENT: "Management",
            FrameType.CONTROL: "Control",
            FrameType.DATA: "Data",
        }
        return names.get(self.frame_type, "Unknown")

    @property
    def subtype_name(self) -> str:
        """Human-readable subtype name."""
        if self.frame_type == FrameType.MANAGEMENT:
            try:
                return ManagementSubtype(self.subtype).name.replace("_", " ").title()
            except ValueError:
                pass
        return f"Subtype {self.subtype}"


def parse_frame_control(fc_bytes: bytes) -> dict:
    """
    Parse the 802.11 Frame Control field (educational).

    Frame Control is the first 2 bytes of any 802.11 frame:
    - Bits 0-1: Protocol Version
    - Bits 2-3: Type (Management/Control/Data)
    - Bits 4-7: Subtype
    - Bit 8: To DS
    - Bit 9: From DS
    - Bit 10: More Fragments
    - Bit 11: Retry
    - Bit 12: Power Management
    - Bit 13: More Data
    - Bit 14: Protected Frame
    - Bit 15: Order
    """
    if len(fc_bytes) < 2:
        return {}

    fc = struct.unpack("<H", fc_bytes[:2])[0]

    return {
        "protocol_version": fc & 0x03,
        "type": (fc >> 2) & 0x03,
        "subtype": (fc >> 4) & 0x0F,
        "to_ds": bool(fc & 0x0100),
        "from_ds": bool(fc & 0x0200),
        "more_fragments": bool(fc & 0x0400),
        "retry": bool(fc & 0x0800),
        "power_management": bool(fc & 0x1000),
        "more_data": bool(fc & 0x2000),
        "protected": bool(fc & 0x4000),
        "order": bool(fc & 0x8000),
    }


def format_mac(mac_bytes: bytes) -> str:
    """Format 6 bytes as a MAC address string."""
    if len(mac_bytes) < 6:
        return "00:00:00:00:00:00"
    return ":".join(f"{b:02x}" for b in mac_bytes[:6])


def calculate_fcs(frame_data: bytes) -> int:
    """
    Calculate Frame Check Sequence (CRC-32) for educational purposes.
    In real 802.11, FCS is the last 4 bytes of each frame.
    """
    import binascii
    return binascii.crc32(frame_data) & 0xFFFFFFFF
