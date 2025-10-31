"""
Scytale cipher implementation.
Transposition cipher using a cylinder with a given number of rows.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cipher_base import CipherBase


class ScytaleCipher(CipherBase):
    """
    Scytale cipher: ancient Greek transposition cipher.

    Text is written in rows and read in columns.
    The 'rails' parameter determines the number of rows.
    """

    def encrypt(self, plaintext: str, rails: int) -> str:
        """
        Encrypt text using Scytale cipher.

        Args:
            plaintext: The text to encrypt
            rails: Number of rows (rails) to use

        Returns:
            Encrypted ciphertext

        Examples:
            >>> cipher = ScytaleCipher()
            >>> cipher.encrypt("HELLO_WORLD", rails=3)
            'HOLELWLOR_D'
        """
        text = self._prepare_text(plaintext)

        if rails <= 0:
            raise ValueError("Rails must be positive")

        if rails == 1:
            return text

        # Create the rail pattern
        result = [''] * rails

        for i, char in enumerate(text):
            result[i % rails] += char

        return ''.join(result)

    def decrypt(self, ciphertext: str, rails: int) -> str:
        """
        Decrypt text using Scytale cipher.

        Args:
            ciphertext: The text to decrypt
            rails: Number of rows (rails) that were used

        Returns:
            Decrypted plaintext

        Examples:
            >>> cipher = ScytaleCipher()
            >>> cipher.decrypt("HOLELWLOR_D", rails=3)
            'HELLO_WORLD'
        """
        text = self._prepare_text(ciphertext)

        if rails <= 0:
            raise ValueError("Rails must be positive")

        if rails == 1:
            return text

        # Calculate the length of each rail
        text_length = len(text)
        rail_lengths = [text_length // rails] * rails

        # Distribute remaining characters
        for i in range(text_length % rails):
            rail_lengths[i] += 1

        # Split the ciphertext into rails
        rails_content = []
        start = 0
        for length in rail_lengths:
            rails_content.append(text[start:start + length])
            start += length

        # Read column by column
        result = []
        for i in range(max(rail_lengths)):
            for rail in rails_content:
                if i < len(rail):
                    result.append(rail[i])

        return ''.join(result)
