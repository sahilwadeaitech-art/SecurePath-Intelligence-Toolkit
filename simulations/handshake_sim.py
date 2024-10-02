"""
WPA2 Handshake Simulation Engine
Provides the educational simulation logic for the 4-way
handshake process visualization.
"""

import os
import hashlib
import hmac
from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum


class HandshakeState(Enum):
    """States of the 4-way handshake simulation."""
    IDLE = "idle"
    MSG1_SENT = "message_1_sent"
    MSG2_SENT = "message_2_sent"
    MSG3_SENT = "message_3_sent"
    MSG4_SENT = "message_4_sent"
    COMPLETE = "complete"
    FAILED = "failed"


@dataclass
class HandshakeContext:
    """Educational simulation context for a WPA2 handshake."""
    ssid: str = "LabNetwork"
    passphrase: str = "SecureP@ss2024"
    ap_mac: str = "aa:bb:cc:11:22:33"
    client_mac: str = "dd:ee:ff:44:55:66"
    anonce: bytes = field(default_factory=lambda: os.urandom(32))
    snonce: bytes = field(default_factory=lambda: os.urandom(32))
    state: HandshakeState = HandshakeState.IDLE
    pmk: Optional[bytes] = None
    ptk: Optional[bytes] = None
    replay_counter: int = 0

    def derive_pmk(self) -> bytes:
        """
        Derive PMK from passphrase and SSID (educational).

        PMK = PBKDF2(HMAC-SHA1, passphrase, ssid, 4096, 256)

        Note: This is a simplified educational demonstration.
        """
        self.pmk = hashlib.pbkdf2_hmac(
            'sha1',
            self.passphrase.encode(),
            self.ssid.encode(),
            4096,
            dklen=32
        )
        return self.pmk

    def derive_ptk(self) -> bytes:
        """
        Derive PTK from PMK, nonces, and MAC addresses (educational).

        PTK = PRF-X(PMK, "Pairwise key expansion",
                    Min(AA,SPA) || Max(AA,SPA) ||
                    Min(ANonce,SNonce) || Max(ANonce,SNonce))
        """
        if not self.pmk:
            self.derive_pmk()

        # Simplified PRF for educational purposes
        data = (
            self.pmk +
            self.anonce +
            self.snonce +
            self.ap_mac.encode() +
            self.client_mac.encode()
        )
        self.ptk = hmac.new(
            self.pmk,
            data,
            hashlib.sha256
        ).digest()

        return self.ptk

    def calculate_mic(self, data: bytes) -> bytes:
        """Calculate MIC for message integrity verification."""
        if not self.ptk:
            return b'\x00' * 16

        # KCK is first 16 bytes of PTK
        kck = self.ptk[:16]
        mic = hmac.new(kck, data, hashlib.sha1).digest()[:16]
        return mic

    def advance_state(self) -> HandshakeState:
        """Advance to the next handshake state."""
        transitions = {
            HandshakeState.IDLE: HandshakeState.MSG1_SENT,
            HandshakeState.MSG1_SENT: HandshakeState.MSG2_SENT,
            HandshakeState.MSG2_SENT: HandshakeState.MSG3_SENT,
            HandshakeState.MSG3_SENT: HandshakeState.MSG4_SENT,
            HandshakeState.MSG4_SENT: HandshakeState.COMPLETE,
        }
        self.state = transitions.get(self.state, HandshakeState.FAILED)
        self.replay_counter += 1
        return self.state

    def get_step_description(self) -> str:
        """Get educational description of current state."""
        descriptions = {
            HandshakeState.IDLE: "Ready to begin handshake simulation",
            HandshakeState.MSG1_SENT: (
                "AP sends Message 1: Contains ANonce (random 32 bytes). "
                "Client can now derive PTK using PMK + ANonce + SNonce + MACs."
            ),
            HandshakeState.MSG2_SENT: (
                "Client sends Message 2: Contains SNonce + MIC. "
                "AP receives SNonce and can independently derive same PTK."
            ),
            HandshakeState.MSG3_SENT: (
                "AP sends Message 3: Contains GTK (encrypted) + MIC. "
                "Confirms AP also derived correct PTK. Install signal."
            ),
            HandshakeState.MSG4_SENT: (
                "Client sends Message 4: ACK confirmation. "
                "Both parties install keys. Encrypted traffic begins."
            ),
            HandshakeState.COMPLETE: (
                "Handshake complete. Secure channel established. "
                "All unicast traffic now encrypted with PTK."
            ),
            HandshakeState.FAILED: "Handshake failed - MIC mismatch or timeout.",
        }
        return descriptions.get(self.state, "Unknown state")
