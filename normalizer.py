"""
Text normalizer for encryption operations.
Converts text to uppercase, removes punctuation, and replaces spaces with underscores.
"""

import re
from typing import Optional


class TextNormalizer:
    """Normalizes text for classical cipher operations."""

    def __init__(self, space_replacement: str = "_"):
        """
        Initialize the text normalizer.

        Args:
            space_replacement: Character to replace spaces with (default: "_")
        """
        self.space_replacement = space_replacement

    def normalize(self, text: str) -> str:
        """
        Normalize text by:
        1. Converting to uppercase
        2. Replacing spaces with specified replacement character
        3. Removing all non-alphabetic characters except the space replacement

        Args:
            text: The input text to normalize

        Returns:
            Normalized text ready for encryption

        Examples:
            >>> normalizer = TextNormalizer()
            >>> normalizer.normalize("Hello, World!")
            'HELLO_WORLD'
            >>> normalizer.normalize("Test 123.")
            'TEST_'
        """
        if not text:
            return ""

        # Convert to uppercase
        normalized = text.upper()

        # Replace spaces with replacement character
        normalized = normalized.replace(" ", self.space_replacement)

        # Remove all characters that are not letters or the space replacement
        # Keep only A-Z and the space replacement character
        pattern = f"[^A-Z{re.escape(self.space_replacement)}]"
        normalized = re.sub(pattern, "", normalized)

        return normalized

    def denormalize(self, text: str, restore_spaces: bool = True) -> str:
        """
        Optional: Convert normalized text back to more readable format.

        Args:
            text: The normalized text
            restore_spaces: Whether to convert space replacements back to spaces

        Returns:
            Denormalized text
        """
        if not text:
            return ""

        if restore_spaces:
            return text.replace(self.space_replacement, " ")

        return text
