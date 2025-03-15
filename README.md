<p align="center">
  <img src="assets/banner/securepath_banner.png" alt="SecurePath Intelligence Toolkit" width="800"/>
</p>

<h1 align="center">SecurePath Intelligence Toolkit</h1>

<p align="center">
  <strong>A modern desktop cybersecurity learning platform for wireless security education,<br>packet visualization, and protocol analysis simulation.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.4.2-00D4FF?style=flat-square" alt="Version"/>
  <img src="https://img.shields.io/badge/python-3.10+-4A9EFF?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/framework-PyQt6-6C63FF?style=flat-square" alt="PyQt6"/>
  <img src="https://img.shields.io/badge/license-MIT-2ED573?style=flat-square" alt="License"/>
  <img src="https://img.shields.io/badge/purpose-educational-FF9F43?style=flat-square" alt="Educational"/>
</p>

<p align="center">
  <img src="screenshots/dashboard_overview.png" alt="Dashboard" width="700"/>
</p>

---

## Overview

SecurePath Intelligence Toolkit is a desktop-based educational platform designed for learning wireless security concepts through interactive visualization, protocol simulation, and hands-on packet analysis labs.

Built as a professional cybersecurity workstation interface, it provides students, educators, and security professionals with an immersive environment for understanding WPA/WPA2/WPA3 protocols, handshake mechanics, and wireless network security fundamentals.

**Key Design Principles:**
- Purely educational and simulation-based
- No real network interaction or packet capture
- Defensive security focused
- Professional-grade UI/UX for engaging learning

---

## Features

### Intelligence Dashboard
Real-time overview panel with simulated telemetry metrics, session tracking, learning progress visualization, and activity timeline.

### Packet Stream Analysis
Live simulated packet stream viewer with frame-type color coding, protocol filtering, frame inspector panel, and hex dump preview. Demonstrates how wireless frames appear in monitoring tools.

### WPA Handshake Simulation Lab
Step-by-step visualization of the WPA2 4-way handshake process including EAPOL message flow, nonce exchange, PMK/PTK derivation explanations, and MIC verification concepts.

### Signal Scanner
Simulated wireless environment scanner showing network discovery, channel distribution, signal strength monitoring, security protocol identification, and vendor detection.

### Password Strength Analyzer
Educational password analysis tool with entropy calculation, brute-force time estimation, character set analysis, common password detection, and security recommendations.

### Router Security Assessment
Comprehensive security checklist for wireless router hardening with severity ratings, configuration recommendations, and an overall security score.

### Protocol Flow Diagrams
Animated educational diagrams showing WPA2 authentication flow, WPA3-SAE handshake, deauthentication concepts, and frame exchange sequences.

### Protocol Explorer
Interactive IEEE 802.11 protocol reference with field-level documentation for beacon frames, EAPOL-Key frames, authentication frames, and deauthentication frames.

---

## Screenshots

| Dashboard | Packet Stream | Handshake Lab |
|-----------|---------------|---------------|
| ![Dashboard](screenshots/dashboard_overview.png) | ![Packets](screenshots/packet_stream.png) | ![Handshake](screenshots/handshake_lab.png) |

| Signal Scanner | Password Analyzer | Protocol Explorer |
|----------------|-------------------|-------------------|
| ![Scanner](screenshots/signal_scanner.png) | ![Password](screenshots/password_analyzer.png) | ![Protocol](screenshots/protocol_explorer.png) |

---

## Installation

### Prerequisites
- Python 3.10 or higher
- pip package manager
- 4GB RAM minimum (8GB recommended)
- Display resolution: 1280x720 minimum (1440x900 recommended)

### Setup

```bash
# Clone the repository
git clone https://github.com/sahilwadeaitech-art/SecurePath-Intelligence-Toolkit.git
cd SecurePath-Intelligence-Toolkit

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate      # Linux/macOS
# venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Launch the application
python main.py
```

### Platform Notes
- **Windows**: Full support with native window decorations
- **macOS**: Supported with standard macOS menu integration
- **Linux**: Requires Qt6 platform plugins (`qt6-wayland` or `qt6-x11`)

---

## Architecture

```
securepath-intelligence-toolkit/
├── main.py                    # Application entry point
├── app/
│   ├── main_window.py         # Primary window container
│   └── sidebar.py             # Navigation component
├── core/
│   ├── config.py              # Configuration management
│   ├── themes.py              # Theme engine (Midnight Tactical)
│   └── logger.py              # Logging infrastructure
├── modules/
│   ├── dashboard.py           # Intelligence dashboard
│   ├── packet_stream.py       # Packet visualization
│   ├── handshake_lab.py       # WPA handshake simulation
│   ├── signal_scanner.py      # Signal analysis
│   ├── password_analyzer.py   # Password strength testing
│   ├── router_security.py     # Router security checklist
│   ├── attack_flows.py        # Protocol flow diagrams
│   └── protocol_explorer.py   # Frame structure reference
├── simulations/
│   └── handshake_sim.py       # Handshake simulation engine
├── packet_engine/
│   └── frame_parser.py        # 802.11 frame parsing utilities
├── telemetry/
│   └── signal_monitor.py      # Signal monitoring simulation
├── visualizations/            # Chart and graph components
├── tests/                     # Test suite
├── docs/                      # Extended documentation
├── assets/                    # Icons, banners, animations
└── logs/                      # Runtime logs
```

---

## Learning Modules

| Module | Topics Covered | Difficulty |
|--------|---------------|------------|
| WPA Fundamentals | PSK, PMK derivation, PBKDF2 | Beginner |
| Handshake Analysis | EAPOL, 4-way handshake, nonces | Intermediate |
| Packet Structure | 802.11 frames, headers, fields | Intermediate |
| Signal Analysis | RSSI, SNR, channels, frequencies | Beginner |
| Router Hardening | WPA3, WPS, firewall, UPnP | Beginner |
| Protocol Flows | Auth sequences, SAE, PMF | Advanced |

---

## Roadmap

### Planned Features
- [ ] Advanced RF environment heatmap visualization
- [ ] Protocol comparison mode (WPA2 vs WPA3 side-by-side)
- [ ] Interactive learning quizzes with scoring
- [ ] Expanded topology mapping with drag-and-drop
- [ ] Packet replay simulation for timing analysis
- [ ] Multi-monitor dashboard support
- [ ] 802.11ax (Wi-Fi 6) protocol modules
- [ ] Export simulation reports to PDF
- [ ] Dark/light theme toggle
- [ ] Plugin system for community modules

### Under Consideration
- Bluetooth security learning module
- Network forensics timeline viewer
- Certificate chain visualization
- VPN tunnel simulation

---

## Disclaimer

> **This project is intended strictly for educational and authorized lab simulation purposes only.**
>
> SecurePath Intelligence Toolkit does not capture real wireless traffic, does not perform actual network attacks, and does not exploit any vulnerabilities. All functionality is simulation-based for educational visualization.
>
> Users are responsible for ensuring compliance with local laws and regulations. This software should only be used in authorized learning environments.

---

## Developer

**Sahil Wade**

Built as a comprehensive learning tool for wireless security education. This project demonstrates modern desktop application development with PyQt6, real-time data visualization, and cybersecurity domain knowledge.

Focused on making complex wireless security concepts accessible through interactive visualization and hands-on simulation.

---

## License

MIT License - see [LICENSE](LICENSE) for details.

---

<p align="center">
  <sub>SecurePath Intelligence Toolkit v1.4.2 | Educational Use Only</sub>
</p>
