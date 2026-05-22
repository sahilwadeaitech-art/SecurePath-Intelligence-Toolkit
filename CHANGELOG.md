# Changelog

## 1.4.2 (2025-03-15)

- Tuned dashboard refresh rate — was eating too much CPU on older machines
- Fixed a memory issue when packet stream runs continuously for a while
- Protocol explorer fields now align properly on 1080p displays
- Sidebar remembers which tab you were on when restarting

## 1.4.0 (2025-02-28)

- Added protocol explorer (full field breakdown for beacon, EAPOL, auth frames)
- WPA3-SAE flow added to the protocol diagrams section
- Hex dump preview in packet inspector
- Channel congestion indicators in signal scanner
- Lazy-loading modules to speed up startup
- Fixed some contrast issues in the theme

## 1.3.1 (2025-01-20)

- Fixed scroll jump in router security checklist
- Password entropy calc was wrong for some special characters
- Cleaned up timer leaks when switching away from handshake module

## 1.3.0 (2025-01-08)

- New module: Router Security Assessment (checklist-based scoring)
- New module: Protocol Flow Diagrams (WPA2 auth, deauth, SAE)
- Signal scanner now color-codes by signal strength
- Sidebar animations feel smoother
- Dashboard cards have hover transitions now

## 1.2.0 (2024-11-15)

- Added password strength analyzer (entropy, crack time, common password check)
- Signal scanner with simulated network table
- Better color coding in packet stream by frame type

## 1.1.0 (2024-10-02)

- WPA handshake simulation lab
- Step-by-step 4-way handshake walkthrough
- Key derivation panel explaining PMK/PTK
- Event log for simulation steps
- Theme cleanup, sidebar fixes

## 1.0.0 (2024-08-20)

- Initial version
- PyQt6 framework, dark theme, sidebar navigation
- Dashboard with metrics
- Packet stream viewer with frame inspector
