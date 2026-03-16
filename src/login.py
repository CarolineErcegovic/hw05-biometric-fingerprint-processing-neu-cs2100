"""
Handles logging in with fingerprint authentication.
"""

import sys

sys.path.append(".")
from src.fingerprint import Fingerprint


class MaxTriesExceededError(Exception):
    """Custom exception raised when maximum authentication attempts are exceeded."""


class Login:
    """Class to handle login attempts with fingerprint authentication."""

    def __init__(self, original: Fingerprint, max_tries: int = 3) -> None:
        """
        Initialize a Login object.

        Args:
            original (Fingerprint): The original authorized fingerprint.
            max_tries (int): Maximum number of allowed failed authentication attempts.
        """
        self._original: Fingerprint = original
        self._max_tries: int = max_tries
        self.__failed_attempts: int = 0

    def authenticate(self, fp: Fingerprint, match_threshold: float = 0.9) -> bool:
        """
        Authenticate a fingerprint against the original fingerprint.

        Args:
            fp (Fingerprint): The fingerprint being used to attempt authentication.
            match_threshold (float): Threshold for determining a fingerprint match.

        Returns:
            bool: True if authentication succeeds, False if authentication fails
                  but the user is not yet locked out.

        Raises:
            MaxTriesExceededError: If the maximum number of authentication attempts
                                   has been exceeded.
        """

        if self.__failed_attempts >= self._max_tries:
            raise MaxTriesExceededError("Maximum authentication attempts exceeded.")

        Fingerprint.match_threshold = match_threshold

        if fp == self._original:
            self.__failed_attempts = 0
            return True

        self.__failed_attempts += 1

        if self.__failed_attempts >= self._max_tries:
            raise MaxTriesExceededError("Maximum authentication attempts exceeded.")

        return False