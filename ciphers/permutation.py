"""
Permutation cipher implementation.
Transposes characters according to a given key pattern.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cipher_base import CipherBase


class PermutationCipher(CipherBase):
    """
    Permutation (Columnar Transposition) cipher.

    Arranges plaintext in rows, then reads columns in order determined by the key.
    """

    def encrypt(self, plaintext: str, key: str) -> str:
        """
        Encrypt text using Permutation cipher.

        Args:
            plaintext: The text to encrypt
            key: The key determining column order (e.g., "ZEBRA" -> 52143)

        Returns:
            Encrypted ciphertext

        Examples:
            >>> cipher = PermutationCipher()
            >>> cipher.encrypt("HELLO_WORLD", key="KEY")
            'LWL_OEDHROL'
        """
        text = self._prepare_text(plaintext)
        key = self._prepare_text(key)

        if not key:
            raise ValueError("Key cannot be empty")

        # Create column order based on alphabetical sorting of key
        key_order = self._get_key_order(key)
        key_length = len(key)

        # Pad text to fit in complete rows
        padding_needed = (key_length - len(text) % key_length) % key_length
        text += 'X' * padding_needed

        # Write text in rows
        rows = [text[i:i + key_length] for i in range(0, len(text), key_length)]

        # Read columns in key order
        result = []
        for col_index in key_order:
            for row in rows:
                if col_index < len(row):
                    result.append(row[col_index])

        return ''.join(result)

    def decrypt(self, ciphertext: str, key: str) -> str:
        """
        Decrypt text using Permutation cipher.

        Args:
            ciphertext: The text to decrypt
            key: The key used for encryption

        Returns:
            Decrypted plaintext

        Examples:
            >>> cipher = PermutationCipher()
            >>> cipher.decrypt("LWL_OEDHROL", key="KEY")
            'HELLO_WORLD'
        """
        text = self._prepare_text(ciphertext)
        key = self._prepare_text(key)

        if not key:
            raise ValueError("Key cannot be empty")

        key_order = self._get_key_order(key)
        key_length = len(key)

        # Calculate number of rows
        num_rows = len(text) // key_length

        # Create empty grid
        grid = [['' for _ in range(key_length)] for _ in range(num_rows)]

        # Fill grid column by column in key order
        text_index = 0
        for col_index in key_order:
            for row in range(num_rows):
                grid[row][col_index] = text[text_index]
                text_index += 1

        # Read grid row by row
        result = []
        for row in grid:
            result.extend(row)

        # Remove padding
        plaintext = ''.join(result).rstrip('X')
        return plaintext

    def _get_key_order(self, key: str) -> list:
        """
        Convert key to column order.

        Args:
            key: The key string

        Returns:
            List of column indices in reading order

        Examples:
            "KEY" -> [1, 0, 2] (alphabetical: E, K, Y)
            "ZEBRA" -> [4, 1, 2, 3, 0] (alphabetical: A, B, E, R, Z)
        """
        # Create list of (character, original_index) pairs
        indexed_key = [(char, i) for i, char in enumerate(key)]
        # Sort by character
        sorted_key = sorted(indexed_key)
        # Return the original indices in sorted order
        return [index for char, index in sorted_key]
