"""
Base class for all classical ciphers.
Provides common interface and functionality.
"""

from abc import ABC, abstractmethod
from normalizer import TextNormalizer


class CipherBase(ABC):
    """Abstract base class for all cipher implementations."""

    def __init__(self, auto_normalize: bool = True):
        """
        Initialize the cipher.

        Args:
            auto_normalize: Whether to automatically normalize input text
        """
        self.normalizer = TextNormalizer()
        self.auto_normalize = auto_normalize

    @abstractmethod
    def encrypt(self, plaintext: str, **kwargs) -> str:
        """
        Encrypt the plaintext.

        Args:
            plaintext: The text to encrypt
            **kwargs: Cipher-specific parameters (e.g., key, shift)

        Returns:
            The encrypted ciphertext
        """
        pass

    @abstractmethod
    def decrypt(self, ciphertext: str, **kwargs) -> str:
        """
        Decrypt the ciphertext.

        Args:
            ciphertext: The text to decrypt
            **kwargs: Cipher-specific parameters (e.g., key, shift)

        Returns:
            The decrypted plaintext
        """
        pass

    def _prepare_text(self, text: str) -> str:
        """
        Prepare text for encryption/decryption.

        Args:
            text: The input text

        Returns:
            Normalized text if auto_normalize is True, otherwise original text
        """
        if self.auto_normalize:
            return self.normalizer.normalize(text)
        return text.upper()
