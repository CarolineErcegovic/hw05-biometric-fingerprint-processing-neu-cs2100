"""
Tests for the Fingerprint class.
"""

import unittest
import sys

sys.path.append(".")
from src.fingerprint import Fingerprint


class TestFingerprint(unittest.TestCase):
    """Unit tests for the Fingerprint class."""

    def test_constructor_stores_values(self) -> None:
        """Test that the constructor correctly stores fingerprint metadata."""
        data = [["A", "B"], ["C", "D"]]
        fp = Fingerprint(data, "Mini", 2025, 2, 2)

        self.assertEqual(fp.name, "Mini")
        self.assertEqual(fp.year, 2025)
        self.assertEqual(fp.rows, 2)
        self.assertEqual(fp.cols, 2)

    def test_constructor_invalid_rows(self) -> None:
        """Test that constructor raises ValueError when row count is incorrect."""
        data = [["A", "B"]]

        with self.assertRaises(ValueError):
            Fingerprint(data, "Mini", 2025, 2, 2)

    def test_str_method(self) -> None:
        """Test the string representation of a fingerprint."""
        data = [["A"]]
        fp = Fingerprint(data, "Mini", 2025, 1, 1)

        self.assertEqual(str(fp), "Fingerprint for: Mini. Year recorded: 2025")

    def test_equal_fingerprints(self) -> None:
        """Test equality when fingerprints are identical."""
        data1 = [["A", "B"], ["C", "D"]]
        data2 = [["A", "B"], ["C", "D"]]

        fp1 = Fingerprint(data1, "Mini", 2025, 2, 2)
        fp2 = Fingerprint(data2, "Mini", 2025, 2, 2)

        self.assertTrue(fp1 == fp2)

    def test_not_equal_different_pixels(self) -> None:
        """Test fingerprints that differ in pixels."""
        data1 = [["A", "B"], ["C", "D"]]
        data2 = [["A", "X"], ["C", "D"]]

        fp1 = Fingerprint(data1, "Mini", 2025, 2, 2)
        fp2 = Fingerprint(data2, "Mini", 2025, 2, 2)

        self.assertFalse(fp1 == fp2)

    def test_not_equal_different_size(self) -> None:
        """Test fingerprints with different dimensions."""
        data1 = [["A", "B"], ["C", "D"]]
        data2 = [["A"]]

        fp1 = Fingerprint(data1, "Mini", 2025, 2, 2)
        fp2 = Fingerprint(data2, "Mini", 2025, 1, 1)

        self.assertFalse(fp1 == fp2)

    def test_eq_with_non_fingerprint(self) -> None:
        """Fingerprint should not equal objects of other types."""
        data = [["A", "B"], ["C", "D"]]
        fp = Fingerprint(data, "Mini", 2025, 2, 2)

        self.assertFalse(fp == "not a fingerprint")
    
    def test_threshold_boundary(self) -> None:
        """Test equality exactly at the threshold."""
        data1 = [["A", "B"], ["C", "D"]]
        data2 = [["A", "B"], ["C", "X"]]  # 3/4 match = 0.75

        fp1 = Fingerprint(data1, "Mini", 2025, 2, 2)
        fp2 = Fingerprint(data2, "Mini", 2025, 2, 2)

        Fingerprint.match_threshold = 0.75
        self.assertTrue(fp1 == fp2)
    
    def test_from_file_reads_data(self) -> None:
        """Test creating a Fingerprint from a file."""
        fp = Fingerprint.from_file("data/Original.txt")

        self.assertIsInstance(fp.name, str)
        self.assertIsInstance(fp.year, int)
        self.assertTrue(fp.rows > 0)
        self.assertTrue(fp.cols > 0)
    
    def test_from_file_comparison(self) -> None:
        """Fingerprints loaded from files should compare correctly."""
        original = Fingerprint.from_file("data/Original.txt")
        variation = Fingerprint.from_file("data/variation1.txt")

        result = original == variation
        self.assertIsInstance(result, bool)