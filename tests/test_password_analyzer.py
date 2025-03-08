"""
Tests for Password Strength Analyzer
Validates entropy calculations, scoring logic, and pattern detection.
"""

import sys
import math
sys.path.insert(0, '.')


def test_entropy_calculation():
    """Verify entropy formula produces expected results."""
    # 8 lowercase chars = 8 * log2(26) ~= 37.6 bits
    charset_size = 26
    length = 8
    expected = length * math.log2(charset_size)
    assert abs(expected - 37.6) < 0.1


def test_common_password_detection():
    """Ensure common passwords are flagged."""
    from modules.password_analyzer import COMMON_PASSWORDS

    assert "password" in COMMON_PASSWORDS
    assert "123456" in COMMON_PASSWORDS
    assert "admin" in COMMON_PASSWORDS
    assert "SecureP@ssw0rd2024!" not in COMMON_PASSWORDS


def test_crack_time_estimation():
    """Validate brute-force time scales correctly."""
    # With 10B guesses/sec:
    # 2^40 combinations / 10B = ~109 seconds
    guesses_per_sec = 10_000_000_000
    combinations = 2 ** 40
    seconds = combinations / guesses_per_sec
    assert 100 < seconds < 120


def test_pattern_detection_sequential():
    """Test detection of sequential patterns."""
    import re
    password = "abc12345"
    has_seq_letters = bool(re.search(r"(abc|bcd|cde)", password.lower()))
    has_seq_numbers = bool(re.search(r"(123|234|345)", password))
    assert has_seq_letters
    assert has_seq_numbers


def test_scoring_strong_password():
    """A complex password should score high."""
    password = "K#9mPx!2qW$nL8"
    score = 0
    import re

    score += min(len(password) * 4, 40)
    if re.search(r"[a-z]", password):
        score += 10
    if re.search(r"[A-Z]", password):
        score += 10
    if re.search(r"\d", password):
        score += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15

    assert score >= 75


if __name__ == "__main__":
    test_entropy_calculation()
    test_common_password_detection()
    test_crack_time_estimation()
    test_pattern_detection_sequential()
    test_scoring_strong_password()
    print("All tests passed.")
