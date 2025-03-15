# Architecture Overview

## Design Philosophy

SecurePath Intelligence Toolkit follows a modular architecture where each learning module operates independently within a shared framework. This allows new educational modules to be added without modifying existing code.

## Core Components

### Application Shell (`app/`)
- `main_window.py` - Window management, module loading, layout orchestration
- `sidebar.py` - Navigation state, module switching, visual indicators

### Theme Engine (`core/themes.py`)
The Midnight Tactical theme provides a consistent visual identity:
- Ultra-dark backgrounds for reduced eye strain
- High-contrast text hierarchy
- Cyan/blue accent system for interactive elements
- Status color coding (green/orange/red/cyan)

### Module System (`modules/`)
Each module is a self-contained QWidget that:
- Receives an `AppConfig` instance
- Manages its own state and timers
- Implements its own UI layout
- Handles user interactions independently

### Simulation Engines (`simulations/`, `telemetry/`)
Backend logic for educational simulations:
- Stateless computation functions
- Configurable parameters
- No external network access

### Packet Engine (`packet_engine/`)
Educational frame parsing utilities:
- Structure definitions for 802.11 frames
- Field extraction and formatting
- No actual packet capture (simulation only)

## Data Flow

```
User Interaction
    └── Sidebar Navigation
         └── Module Activation (QStackedWidget)
              └── Module-specific UI
                   └── Simulation Engine (if applicable)
                        └── Visualization Update
```

## Key Design Decisions

1. **PyQt6 over web frameworks** - Native performance, no browser overhead, desktop-native feel
2. **No real network interaction** - Purely educational, no liability concerns
3. **Simulated data** - Reproducible, safe, controllable learning environment
4. **Modular architecture** - Easy to extend with new learning topics
5. **Single-window MDI** - All modules accessible from sidebar, no window management complexity
