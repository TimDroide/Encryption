"""
Beaufort cipher implementation.
Similar to Vigen\u00e8re but uses reciprocal substitution.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cipher_base import CipherBase


class BeaufortCipher(CipherBase):
    """
    Beaufort cipher: reciprocal variant of Vigen\u00e8re.

    Formula: C = (K - P) mod 26
    The cipher is reciprocal, meaning encryption and decryption use the same process.
    """

    ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def encrypt(self, plaintext: str, key: str) -> str:
        """
        Encrypt text using Beaufort cipher.

        Args:
            plaintext: The text to encrypt
            key: The encryption key (will be normalized)

        Returns:
            Encrypted ciphertext

        Examples:
            >>> cipher = BeaufortCipher()
            >>> cipher.encrypt("HELLO", key="KEY")
            'GCVRZ'
        """
        text = self._prepare_text(plaintext)
        key = self._prepare_text(key)

        if not key:
            raise ValueError("Key cannot be empty")

        result = []
        key_index = 0

        for char in text:
            if char in self.ALPHABET:
                # Beaufort formula: (key - plaintext) mod 26
                key_value = self.ALPHABET.index(key[key_index % len(key)])
                text_value = self.ALPHABET.index(char)
                new_index = (key_value - text_value) % len(self.ALPHABET)
                result.append(self.ALPHABET[new_index])
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)

        return "".join(result)

    def decrypt(self, ciphertext: str, key: str) -> str:
        """
        Decrypt text using Beaufort cipher.

        Args:
            ciphertext: The text to decrypt
            key: The decryption key (same as encryption key)

        Returns:
            Decrypted plaintext

        Note:
            The Beaufort cipher is reciprocal, so decryption is the same as encryption.

        Examples:
            >>> cipher = BeaufortCipher()
            >>> cipher.decrypt("GCVRZ", key="KEY")
            'HELLO'
        """
        # Beaufort is reciprocal - encryption and decryption are the same
        return self.encrypt(ciphertext, key)
