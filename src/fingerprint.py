"""
Stores data for a user's fingerprint, including the pixel data and metadata such as name and year.
"""
from __future__ import annotations

class Fingerprint:
    """Class to represent a fingerprint with associated metadata."""

    match_threshold: float = 0.9

    def __init__(
        self, data: list[list[str]], name: str, year: int, rows: int, cols: int
    ) -> None:
        """
        Initialize a Fingerprint object with the given data and metadata.

        Arguments:
            data (list[list[str]]): 2D list representing the fingerprint pixels
            name (str): Name associated with the fingerprint
            year (int): Year the fingerprint was recorded
            rows (int): Number of rows in the fingerprint data
            cols (int): Number of columns in the fingerprint data
        
        Raises:
            ValueError: If the data does not have the specified number of rows, or if
                    any row has more than the specified number of columns.
        """

        if len(data) != rows:
            raise ValueError("Incorrect number of rows")

        for row in data:
            if len(row) > cols:
                raise ValueError("Row has more columns than expected")

        self._data: list[list[str]] = [r.copy() for r in data]
        self._name: str = name
        self._year: int = year
        self._rows: int = rows
        self._cols: int = cols

    @classmethod
    def from_file(cls: type[Fingerprint], filename: str) -> Fingerprint:
        """
        Create a Fingerprint object by reading fingerprint data from the file.
        
        Args:
            filename (str): The path to the file containing the fingerprint data.
        
        Returns:
            Fingerprint: A new instance of the Fingerprint class initialized with 
                the data from the file
        
        Raises:
            FileNotFoundError: If the specified file does not exist.
        """

        with open(filename, "r", encoding="utf-8") as f:
            name: str = f.readline().strip()
            year: int = int(f.readline().strip())
            rows: int = int(f.readline().strip())
            cols: int = int(f.readline().strip())

            data: list[list[str]] = []

            for _ in range(rows):
                line: str = f.readline().rstrip()
                data.append(list(line[:cols]))

        return cls(data, name, year, rows, cols)

    @property
    def rows(self) -> int:
        """
        Returns the number of rows in the fingerprint data.

        Returns:
            int: Number of rows
        """
        return self._rows

    @property
    def cols(self) -> int:
        """
        Returns the number of columns in the fingerprint data.

        Returns:
            int: Number of columns
        """
        return self._cols

    @property
    def name(self) -> str:
        """
        Returns the name associated with the fingerprint.

        Returns:
            str: Name of the fingerprint owner
        """
        return self._name

    @property
    def year(self) -> int:
        """
        Returns the year the fingerprint was recorded.

        Returns:
            int: Year the fingerprint was recorded
        """
        return self._year

    def __str__(self) -> str:
        """
        Returns a string representation of the fingerprint.

        Returns:
            str: Formatted fingerprint description
        """
        return f"Fingerprint for: {self._name}. Year recorded: {self._year}"

    def __eq__(self, other: object) -> bool:
        """
        Compares two fingerprints to determine if they match within the threshold.

        Args:
            other (object): Another object to compare

        Returns:
            bool: True if the fingerprints match within the threshold, otherwise False
        """

        if not isinstance(other, Fingerprint):
            return False

        if self._rows != other._rows or self._cols != other._cols:
            return False

        total_pixels: int = self._rows * self._cols
        match_count: int = 0

        for r in range(self._rows):
            for c in range(min(len(self._data[r]), len(other._data[r]))):
                if self._data[r][c] == other._data[r][c]:
                    match_count += 1

        accuracy: float = match_count / total_pixels

        return accuracy >= Fingerprint.match_threshold