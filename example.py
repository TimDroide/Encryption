#!/usr/bin/env python3
"""
Example usage of the encryption tool.
Demonstrates how to use various ciphers programmatically.
"""

from main import quick_encrypt, quick_decrypt


def main():
    """Run example encryptions with different ciphers."""

    print("=" * 70)
    print("Classical Cipher Encryption - Examples")
    print("=" * 70)

    # Example text
    original_text = "Meet me at the park at midnight!"

    print(f"\nOriginal text: \"{original_text}\"")
    print("\n" + "-" * 70)

    # Caesar Cipher
    print("\n1. CAESAR CIPHER (shift=5)")
    encrypted = quick_encrypt('caesar', original_text, shift=5)
    print(f"   Encrypted: {encrypted}")
    decrypted = quick_decrypt('caesar', encrypted, shift=5)
    print(f"   Decrypted: {decrypted}")

    # Vigenère Cipher
    print("\n2. VIGENÈRE CIPHER (key='SECRET')")
    encrypted = quick_encrypt('vigenere', original_text, key='SECRET')
    print(f"   Encrypted: {encrypted}")
    decrypted = quick_decrypt('vigenere', encrypted, key='SECRET')
    print(f"   Decrypted: {decrypted}")

    # Beaufort Cipher
    print("\n3. BEAUFORT CIPHER (key='CRYPTO')")
    encrypted = quick_encrypt('beaufort', original_text, key='CRYPTO')
    print(f"   Encrypted: {encrypted}")
    decrypted = quick_decrypt('beaufort', encrypted, key='CRYPTO')
    print(f"   Decrypted: {decrypted}")

    # Scytale Cipher
    print("\n4. SCYTALE CIPHER (rails=4)")
    encrypted = quick_encrypt('scytale', original_text, rails=4)
    print(f"   Encrypted: {encrypted}")
    decrypted = quick_decrypt('scytale', encrypted, rails=4)
    print(f"   Decrypted: {decrypted}")

    # Permutation Cipher
    print("\n5. PERMUTATION CIPHER (key='ZEBRA')")
    encrypted = quick_encrypt('permutation', original_text, key='ZEBRA')
    print(f"   Encrypted: {encrypted}")
    decrypted = quick_decrypt('permutation', encrypted, key='ZEBRA')
    print(f"   Decrypted: {decrypted}")

    # Polybius Square
    print("\n6. POLYBIUS SQUARE")
    encrypted = quick_encrypt('polybius', original_text)
    print(f"   Encrypted: {encrypted}")
    decrypted = quick_decrypt('polybius', encrypted)
    print(f"   Decrypted: {decrypted}")

    print("\n" + "=" * 70)
    print("All encryptions completed successfully!")
    print("=" * 70)


if __name__ == "__main__":
    main()
