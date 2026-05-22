# Contributing

Contributions are welcome — especially around new protocol visualizations, UI improvements, or cross-platform fixes.

## Dev Setup

```bash
git clone https://github.com/sahilwadeaitech-art/SecurePath-Intelligence-Toolkit.git
cd SecurePath-Intelligence-Toolkit
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Making Changes

1. Fork and branch off `main`
2. Keep commits focused — one thing per commit
3. Run `python -m pytest tests/` before submitting
4. Open a PR with a clear description of what changed and why

## Style

- PEP 8
- Type hints where it makes sense
- Docstrings for public functions
- Keep individual modules self-contained

## Good First Issues

- Additional protocol visualizations (802.11ax frames, etc.)
- Accessibility improvements
- Testing on different platforms
- New chart/graph widgets

## Commit Format

Nothing too strict. Just be descriptive:

```
add channel heatmap to signal scanner
fix EAPOL field alignment on small screens
refactor signal calc into utility
```
