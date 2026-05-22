# Architecture Notes

Quick overview of how things are structured.

## Layout

- `app/` — The shell. Main window, sidebar, header bar.
- `core/` — Shared stuff: config values, theme colors/stylesheet, logging setup.
- `modules/` — Each tab in the sidebar is a module. They're all independent QWidgets.
- `simulations/` — Backend logic for the handshake sim (key derivation, state machine).
- `packet_engine/` — Utilities for parsing/formatting 802.11 frame structures.
- `telemetry/` — Signal monitor simulation (fake RF readings).
- `visualizations/` — Reusable chart components (signal graphs, bar charts).

## How modules work

Each module gets an `AppConfig` instance and builds its own UI. They manage their own timers and state. The main window holds them in a `QStackedWidget` and just switches the visible index when you click sidebar items.

No shared mutable state between modules — they don't talk to each other.

## Why PyQt6

Tried Electron first, it was too heavy. Looked at Dear ImGui but wanted proper widget layouts. PyQt6 gives native performance and good enough styling through QSS. The dark theme is just one big stylesheet.

## Simulation approach

Everything is fake data. Packet stream generates random but structurally correct frames. Signal scanner creates a fixed set of networks with randomized signal fluctuation. Handshake lab walks through a state machine with configurable timing.

No sockets, no pcap, no actual network I/O anywhere in the codebase.
