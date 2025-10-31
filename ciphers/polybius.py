"""
Polybius square cipher implementation.
Maps letters to two-digit coordinates in a 5x5 grid.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cipher_base import CipherBase


class PolybiusCipher(CipherBase):
    """
    Polybius square cipher: maps each letter to row/column coordinates.

    Uses a 5x5 grid (I and J share the same cell).
    Standard layout:
      1 2 3 4 5
    1 A B C D E
    2 F G H I K
    3 L M N O P
    4 Q R S T U
    5 V W X Y Z
    """

    # Standard Polybius square (I/J combined)
    SQUARE = [
        ['A', 'B', 'C', 'D', 'E'],
        ['F', 'G', 'H', 'I', 'K'],
        ['L', 'M', 'N', 'O', 'P'],
        ['Q', 'R', 'S', 'T', 'U'],
        ['V', 'W', 'X', 'Y', 'Z']
    ]

    def __init__(self, auto_normalize: bool = True):
        """Initialize Polybius cipher with letter-to-coordinate mapping."""
        super().__init__(auto_normalize)

        # Create letter to coordinate mapping
        self.letter_to_coord = {}
        self.coord_to_letter = {}

        for row in range(5):
            for col in range(5):
                letter = self.SQUARE[row][col]
                coord = str(row + 1) + str(col + 1)
                self.letter_to_coord[letter] = coord
                self.coord_to_letter[coord] = letter

        # J maps to same coordinate as I
        self.letter_to_coord['J'] = self.letter_to_coord['I']

    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt text using Polybius square.

        Args:
            plaintext: The text to encrypt

        Returns:
            Encrypted ciphertext (numeric pairs)

        Examples:
            >>> cipher = PolybiusCipher()
            >>> cipher.encrypt("HELLO")
            '2315313134'
        """
        text = self._prepare_text(plaintext)
        result = []

        for char in text:
            if char in self.letter_to_coord:
                result.append(self.letter_to_coord[char])
            elif char == '_':
                # Keep underscores as a separator
                result.append('_')
            else:
                # Skip unknown characters
                pass

        return ''.join(result)

    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt text using Polybius square.

        Args:
            ciphertext: The numeric text to decrypt

        Returns:
            Decrypted plaintext

        Examples:
            >>> cipher = PolybiusCipher()
            >>> cipher.decrypt("2315313134")
            'HELLO'
        """
        text = ciphertext.upper()
        result = []
        i = 0

        while i < len(text):
            if text[i] == '_':
                result.append('_')
                i += 1
            elif i + 1 < len(text) and text[i].isdigit() and text[i + 1].isdigit():
                coord = text[i:i + 2]
                if coord in self.coord_to_letter:
                    result.append(self.coord_to_letter[coord])
                i += 2
            else:
                i += 1

        return ''.join(result)
