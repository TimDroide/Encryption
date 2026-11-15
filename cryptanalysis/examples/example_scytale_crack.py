"""
Example: Cracking Scytale cipher.

Demonstrates various ways to crack a Scytale (transposition) cipher.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from cryptanalysis.crackers.scytale_cracker import ScytaleCracker
from ciphers.scytale import ScytaleCipher


def example_basic_crack():
    """Basic Scytale cipher cracking."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Scytale Crack")
    print("="*70 + "\n")

    # Create some test ciphertext (rails=4)
    cipher = ScytaleCipher()
    plaintext = "THE_QUICK_BROWN_FOX_JUMPS_OVER_THE_LAZY_DOG"
    ciphertext = cipher.encrypt(plaintext, rails=4)

    print(f"Original: {plaintext}")
    print(f"Encrypted (rails=4): {ciphertext}")

    # Now crack it
    cracker = ScytaleCracker(language='english')
    rails, decrypted = cracker.crack(ciphertext, max_rails=20)

    print(f"\nCracked!")
    print(f"Rails: {rails}")
    print(f"Plaintext: {decrypted}")


def example_detailed_analysis():
    """Detailed analysis showing top candidates."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Detailed Analysis")
    print("="*70 + "\n")

    ciphertext = "HOLELWLOR_D"

    cracker = ScytaleCracker(language='english')

    # Show detailed analysis
    cracker.analyze_with_details(ciphertext, max_rails=10, top_results=3)


def example_brute_force():
    """Get all results sorted by score."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Brute Force All Rail Counts")
    print("="*70 + "\n")

    ciphertext = "TSUHSYEITAAECMGETLSNR"

    cracker = ScytaleCracker(language='english')

    # Get all results
    results = cracker.brute_force(ciphertext, max_rails=15, top_results=10)

    print(f"Ciphertext: {ciphertext}")
    print(f"\nTop 10 Results:")
    print("-" * 70)

    for i, (rails, score, plaintext) in enumerate(results, 1):
        print(f"{i:2d}. Rails={rails:2d} Score={score:6.2f}: {plaintext}")


def example_longer_text():
    """Example with longer text."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Longer Text")
    print("="*70 + "\n")

    # Create a longer ciphertext
    cipher = ScytaleCipher()
    plaintext = "THIS_IS_A_SECRET_MESSAGE_THAT_WAS_ENCRYPTED_USING_THE_SCYTALE_CIPHER_WITH_SEVEN_RAILS"
    ciphertext = cipher.encrypt(plaintext, rails=7)

    print(f"Encrypted message (rails=7):")
    print(f"{ciphertext}")

    # Crack it
    cracker = ScytaleCracker(language='english')

    print(f"\nAttempting to crack...")
    rails, decrypted = cracker.crack(ciphertext, max_rails=20)

    print(f"\nSuccess!")
    print(f"Detected rails: {rails}")
    print(f"Decrypted: {decrypted}")


def example_german_text():
    """Example with German text."""
    print("\n" + "="*70)
    print("EXAMPLE 5: German Text")
    print("="*70 + "\n")

    # German text encrypted with Scytale
    cipher = ScytaleCipher()
    plaintext = "DIES_IST_EINE_GEHEIME_NACHRICHT"
    ciphertext = cipher.encrypt(plaintext, rails=5)

    print(f"German plaintext: {plaintext}")
    print(f"Encrypted (rails=5): {ciphertext}")

    # Crack with German language profile
    cracker = ScytaleCracker(language='german')
    rails, decrypted = cracker.crack(ciphertext, max_rails=15)

    print(f"\nCracked with German profile!")
    print(f"Rails: {rails}")
    print(f"Plaintext: {decrypted}")


def main():
    """Run all examples."""
    example_basic_crack()
    example_detailed_analysis()
    example_brute_force()
    example_longer_text()
    example_german_text()


if __name__ == '__main__':
    main()
