"""
Tests for the Login class
"""

import unittest
import sys
sys.path.append(".")
from src.fingerprint import Fingerprint
from src.login import Login, MaxTriesExceededError

class TestLogin(unittest.TestCase):
    """Unit tests for the Login class."""

    def setUp(self) -> None:
        """Create fingerprints and a login object for testing."""
        data = [["A", "B"], ["C", "D"]]
        self.original = Fingerprint(data, "Mini", 2025, 2, 2)
        self.login = Login(self.original, max_tries=3)

    def test_successful_authentication(self) -> None:
        """Test that authentication succeeds for matching fingerprints."""
        fp = Fingerprint([["A", "B"], ["C", "D"]], "Mini", 2025, 2, 2)
        self.assertTrue(self.login.authenticate(fp))

    def test_failed_authentication(self) -> None:
        """Test authentication failure without exceeding max tries."""
        fp = Fingerprint([["X", "Y"], ["Z", "W"]], "Other", 2024, 2, 2)
        self.assertFalse(self.login.authenticate(fp))

    def test_reset_failed_attempts_on_success(self) -> None:
        """Test that failed attempts reset after a successful login."""
        wrong = Fingerprint([["X", "Y"], ["Z", "W"]], "Other", 2024, 2, 2)
        correct = Fingerprint([["A", "B"], ["C", "D"]], "Mini", 2025, 2, 2)

        self.login.authenticate(wrong)
        self.assertTrue(self.login.authenticate(correct))

    def test_exceed_max_tries(self) -> None:
        """Test that MaxTriesExceededError is raised after too many attempts."""
        wrong = Fingerprint([["X", "Y"], ["Z", "W"]], "Other", 2024, 2, 2)

        self.login.authenticate(wrong)
        self.login.authenticate(wrong)

        with self.assertRaises(MaxTriesExceededError):
            self.login.authenticate(wrong)

    def test_threshold_parameter(self) -> None:
        """Test that match_threshold parameter affects authentication."""
        data1 = [["A", "B"], ["C", "D"]]
        data2 = [["A", "B"], ["C", "X"]]

        original = Fingerprint(data1, "Mini", 2025, 2, 2)
        login = Login(original)

        test_fp = Fingerprint(data2, "Mini", 2025, 2, 2)

        self.assertTrue(login.authenticate(test_fp, match_threshold=0.5))
    
    def test_locked_out_before_attempt(self) -> None:
        """Test that authentication immediately raises error if already locked out."""
        wrong = Fingerprint([["X", "Y"], ["Z", "W"]], "Other", 2024, 2, 2)

        self.login.authenticate(wrong)
        self.login.authenticate(wrong)

        try:
            self.login.authenticate(wrong)
        except MaxTriesExceededError:
            pass

        with self.assertRaises(MaxTriesExceededError):
            self.login.authenticate(wrong)
    
    def test_authenticate_with_non_fingerprint(self) -> None:
        """authenticate should return False when given a non-Fingerprint."""
        self.assertFalse(self.login.authenticate("not a fingerprint")) # type: ignore[arg-type]
    
    def test_max_tries_one(self) -> None:
        """Ensure lockout occurs correctly when max_tries is 1."""
        wrong = Fingerprint([["X", "Y"], ["Z", "W"]], "Other", 2024, 2, 2)
        login = Login(self.original, max_tries=1)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(wrong)