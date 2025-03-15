# Contributing to SecurePath Intelligence Toolkit

Thank you for your interest in contributing! This project welcomes contributions that improve the educational value, visualization quality, and overall user experience.

## Getting Started

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Run tests: `python -m pytest tests/`
5. Submit a pull request

## Development Setup

```bash
# Clone the repository
git clone https://github.com/sahilwadeaitech-art/SecurePath-Intelligence-Toolkit.git
cd SecurePath-Intelligence-Toolkit

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## Code Standards

- Follow PEP 8 style guidelines
- Use type hints where practical
- Document public functions with docstrings
- Keep modules focused and single-purpose
- Use descriptive variable and function names

## Areas for Contribution

### High Priority
- Additional protocol visualizations
- Improved animation smoothness
- Accessibility improvements
- Cross-platform testing (Windows/Linux/macOS)

### Educational Content
- New learning modules (802.11ax, WPA3-Enterprise)
- Improved diagram accuracy
- Additional protocol field documentation
- Quiz/assessment features

### UI/UX
- Dashboard widget improvements
- Theme refinements
- Responsive layout enhancements
- New visualization components

## Commit Messages

Use clear, descriptive commit messages:

```
feat: add channel congestion heatmap visualization
fix: correct EAPOL frame field alignment in protocol explorer
docs: update installation guide for Linux
refactor: extract signal calculation to utility module
```

## Pull Request Process

1. Update documentation if adding new features
2. Ensure all existing tests still pass
3. Add tests for new functionality where applicable
4. Update CHANGELOG.md with your changes
5. Request review from maintainer

## Code of Conduct

- Be respectful and constructive
- Focus on educational value
- Never contribute code that could be used maliciously
- Keep discussions professional and inclusive

## Questions?

Open a discussion or reach out if you're unsure about anything. We appreciate all contributions, no matter how small.
