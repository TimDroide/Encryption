#!/usr/bin/env python3
"""
Main interface for classical cipher encryption/decryption.
Provides an easy-to-use CLI for encrypting text with various ciphers.
"""

from ciphers.caesar import CaesarCipher
from ciphers.vigenere import VigenereCipher
from ciphers.beaufort import BeaufortCipher
from ciphers.scytale import ScytaleCipher
from ciphers.permutation import PermutationCipher
from ciphers.polybius import PolybiusCipher


class EncryptionInterface:
    """Main interface for encryption operations."""

    def __init__(self):
        """Initialize all available ciphers."""
        self.ciphers = {
            'caesar': CaesarCipher(),
            'vigenere': VigenereCipher(),
            'beaufort': BeaufortCipher(),
            'scytale': ScytaleCipher(),
            'permutation': PermutationCipher(),
            'polybius': PolybiusCipher(),
        }

    def list_ciphers(self):
        """List all available ciphers."""
        print("\nAvailable ciphers:")
        print("1. caesar       - Caesar cipher (shift-based)")
        print("2. vigenere     - Vigenere cipher (keyword-based)")
        print("3. beaufort     - Beaufort cipher (reciprocal Vigenere)")
        print("4. scytale      - Scytale cipher (transposition)")
        print("5. permutation  - Permutation/Columnar transposition cipher")
        print("6. polybius     - Polybius square cipher (letter-to-number)")

    def encrypt_text(self, cipher_name: str, text: str, **params):
        """
        Encrypt text using specified cipher.

        Args:
            cipher_name: Name of the cipher to use
            text: Text to encrypt
            **params: Cipher-specific parameters

        Returns:
            Encrypted text
        """
        if cipher_name not in self.ciphers:
            raise ValueError(f"Unknown cipher: {cipher_name}")

        cipher = self.ciphers[cipher_name]
        return cipher.encrypt(text, **params)

    def decrypt_text(self, cipher_name: str, text: str, **params):
        """
        Decrypt text using specified cipher.

        Args:
            cipher_name: Name of the cipher to use
            text: Text to decrypt
            **params: Cipher-specific parameters

        Returns:
            Decrypted text
        """
        if cipher_name not in self.ciphers:
            raise ValueError(f"Unknown cipher: {cipher_name}")

        cipher = self.ciphers[cipher_name]
        return cipher.decrypt(text, **params)


def interactive_mode():
    """Run the program in interactive mode."""
    interface = EncryptionInterface()

    print("=" * 60)
    print("Classical Cipher Encryption Tool")
    print("=" * 60)

    interface.list_ciphers()

    while True:
        print("\n" + "-" * 60)
        print("Options: [e]ncrypt, [d]ecrypt, [l]ist ciphers, [q]uit")
        choice = input("Choose an option: ").lower().strip()

        if choice == 'q':
            print("Goodbye!")
            break

        if choice == 'l':
            interface.list_ciphers()
            continue

        if choice not in ['e', 'd']:
            print("Invalid option. Please choose e, d, l, or q.")
            continue

        # Get cipher name
        cipher_name = input("Enter cipher name: ").lower().strip()
        if cipher_name not in interface.ciphers:
            print(f"Unknown cipher: {cipher_name}")
            continue

        # Get text
        text = input("Enter text: ").strip()
        if not text:
            print("Text cannot be empty.")
            continue

        # Get cipher-specific parameters
        params = {}
        try:
            if cipher_name == 'caesar':
                shift = input("Enter shift (default 3): ").strip()
                params['shift'] = int(shift) if shift else 3

            elif cipher_name in ['vigenere', 'beaufort', 'permutation']:
                key = input("Enter key: ").strip()
                if not key:
                    print("Key cannot be empty.")
                    continue
                params['key'] = key

            elif cipher_name == 'scytale':
                rails = input("Enter number of rails: ").strip()
                if not rails:
                    print("Rails cannot be empty.")
                    continue
                params['rails'] = int(rails)

            # Perform encryption/decryption
            if choice == 'e':
                result = interface.encrypt_text(cipher_name, text, **params)
                print(f"\nEncrypted: {result}")
            else:
                result = interface.decrypt_text(cipher_name, text, **params)
                print(f"\nDecrypted: {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")


def quick_encrypt(cipher_name: str, text: str, **params):
    """
    Quick encryption function for programmatic use.

    Args:
        cipher_name: Name of the cipher
        text: Text to encrypt
        **params: Cipher parameters

    Returns:
        Encrypted text

    Examples:
        >>> quick_encrypt('caesar', 'Hello, World!', shift=5)
        'MJQQT_BTWQI'
        >>> quick_encrypt('vigenere', 'Secret Message', key='KEY')
        'CIORIX_WICCEKI'
    """
    interface = EncryptionInterface()
    return interface.encrypt_text(cipher_name, text, **params)


def quick_decrypt(cipher_name: str, text: str, **params):
    """
    Quick decryption function for programmatic use.

    Args:
        cipher_name: Name of the cipher
        text: Text to decrypt
        **params: Cipher parameters

    Returns:
        Decrypted text

    Examples:
        >>> quick_decrypt('caesar', 'MJQQT_BTWQI', shift=5)
        'HELLO_WORLD'
    """
    interface = EncryptionInterface()
    return interface.decrypt_text(cipher_name, text, **params)


if __name__ == "__main__":
    interactive_mode()
