"""
Caesar cipher implementation.
Shifts each letter by a fixed number of positions in the alphabet.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cipher_base import CipherBase


class CaesarCipher(CipherBase):
    """
    Caesar cipher: shifts each letter by a fixed amount.

    Example:
        With shift=3: A->D, B->E, ..., X->A, Y->B, Z->C
    """

    ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encrypt(self, plaintext: str, shift: int = 3) -> str:
        """
        Encrypt text using Caesar cipher.

        Args:
            plaintext: The text to encrypt
            shift: Number of positions to shift (default: 3)

        Returns:
            Encrypted ciphertext

        Examples:
            >>> cipher = CaesarCipher()
            >>> cipher.encrypt("HELLO", shift=3)
            'KHOOR'
        """
        text = self._prepare_text(plaintext)
        result = []

        for char in text:
            if char in self.ALPHABET:
                old_index = self.ALPHABET.index(char)
                new_index = (old_index + shift) % len(self.ALPHABET)
                result.append(self.ALPHABET[new_index])
            else:
                # Keep non-alphabetic characters (like _) unchanged
                result.append(char)

        return "".join(result)

    def decrypt(self, ciphertext: str, shift: int = 3) -> str:
        """
        Decrypt text using Caesar cipher.

        Args:
            ciphertext: The text to decrypt
            shift: Number of positions that were shifted (default: 3)

        Returns:
            Decrypted plaintext

        Examples:
            >>> cipher = CaesarCipher()
            >>> cipher.decrypt("KHOOR", shift=3)
            'HELLO'
        """
        # Decryption is just encryption with negative shift
        return self.encrypt(ciphertext, shift=-shift)
