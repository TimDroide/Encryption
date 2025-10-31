"""
Vigen\u00e8re cipher implementation.
Uses a keyword to perform multiple Caesar shifts.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cipher_base import CipherBase


class VigenereCipher(CipherBase):
    """
    Vigen\u00e8re cipher: uses a keyword to shift letters by varying amounts.

    Each letter in the key determines the shift for the corresponding plaintext letter.
    """

    ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encrypt(self, plaintext: str, key: str) -> str:
        """
        Encrypt text using Vigen\u00e8re cipher.

        Args:
            plaintext: The text to encrypt
            key: The encryption key (will be normalized)

        Returns:
            Encrypted ciphertext

        Examples:
            >>> cipher = VigenereCipher()
            >>> cipher.encrypt("HELLO", key="KEY")
            'RIJVS'
        """
        text = self._prepare_text(plaintext)
        key = self._prepare_text(key)

        if not key:
            raise ValueError("Key cannot be empty")

        result = []
        key_index = 0

        for char in text:
            if char in self.ALPHABET:
                # Get shift from key
                shift = self.ALPHABET.index(key[key_index % len(key)])
                # Apply shift
                old_index = self.ALPHABET.index(char)
                new_index = (old_index + shift) % len(self.ALPHABET)
                result.append(self.ALPHABET[new_index])
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)

        return "".join(result)

    def decrypt(self, ciphertext: str, key: str) -> str:
        """
        Decrypt text using Vigen\u00e8re cipher.

        Args:
            ciphertext: The text to decrypt
            key: The decryption key (same as encryption key)

        Returns:
            Decrypted plaintext

        Examples:
            >>> cipher = VigenereCipher()
            >>> cipher.decrypt("RIJVS", key="KEY")
            'HELLO'
        """
        text = self._prepare_text(ciphertext)
        key = self._prepare_text(key)

        if not key:
            raise ValueError("Key cannot be empty")

        result = []
        key_index = 0

        for char in text:
            if char in self.ALPHABET:
                # Get shift from key
                shift = self.ALPHABET.index(key[key_index % len(key)])
                # Apply reverse shift
                old_index = self.ALPHABET.index(char)
                new_index = (old_index - shift) % len(self.ALPHABET)
                result.append(self.ALPHABET[new_index])
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)

        return "".join(result)
