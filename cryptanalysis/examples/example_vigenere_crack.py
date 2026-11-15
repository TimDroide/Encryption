"""
Example: Cracking Vigenere cipher.

Demonstrates various ways to crack a Vigenere cipher.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from cryptanalysis.crackers.vigenere_cracker import VigenereCracker
from cryptanalysis.analyzers import find_repeated_sequences
from ciphers.vigenere import VigenereCipher


def example_basic_crack():
    """Basic Vigenere cipher cracking."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Vigenere Crack")
    print("="*70 + "\n")

    # Create test ciphertext (key="SECRET")
    cipher = VigenereCipher()
    plaintext = "THE_QUICK_BROWN_FOX_JUMPS_OVER_THE_LAZY_DOG"
    key = "SECRET"
    ciphertext = cipher.encrypt(plaintext, key)

    print(f"Original: {plaintext}")
    print(f"Key: {key}")
    print(f"Encrypted: {ciphertext}")

    # Now crack it
    cracker = VigenereCracker(language='english')
    found_key, decrypted = cracker.crack(ciphertext, max_key_length=15)

    print(f"\nCracked!")
    print(f"Found key: {found_key}")
    print(f"Plaintext: {decrypted}")


def example_key_length_analysis():
    """Demonstrate key length detection."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Key Length Analysis")
    print("="*70 + "\n")

    ciphertext = "RIJVSUYVJN"

    cracker = VigenereCracker(language='english')

    # Kasiski examination
    print("Kasiski Examination:")
    kasiski_lengths = cracker.kasiski_examination(ciphertext)
    print(f"Suggested key lengths: {kasiski_lengths[:5]}")

    # IoC test
    print("\nIndex of Coincidence Test:")
    ioc_results = cracker.index_of_coincidence_test(ciphertext, max_key_length=12)
    print("Top 5 key lengths by IoC:")
    for length, ioc in ioc_results[:5]:
        print(f"  Length {length}: IoC = {ioc:.4f}")

    # Combined analysis
    estimated_length = cracker.find_key_length(ciphertext, max_length=12)
    print(f"\nEstimated key length: {estimated_length}")


def example_detailed_analysis():
    """Detailed analysis with multiple key length attempts."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Detailed Analysis")
    print("="*70 + "\n")

    cipher = VigenereCipher()
    plaintext = "ATTACK_AT_DAWN_ATTACK_AT_DAWN_ATTACK_AT_DAWN"
    key = "CIPHER"
    ciphertext = cipher.encrypt(plaintext, key)

    print(f"Encrypted with key '{key}':")
    print(f"{ciphertext}\n")

    cracker = VigenereCracker(language='english')

    # Show detailed analysis
    cracker.analyze_with_details(ciphertext, max_key_length=12, top_results=3)


def example_kasiski_with_repetitions():
    """Demonstrate Kasiski examination with repeated sequences."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Kasiski Examination with Repeated Text")
    print("="*70 + "\n")

    # Text with repetitions to demonstrate Kasiski
    cipher = VigenereCipher()
    plaintext = "THE_ENEMY_WILL_ATTACK_THE_ENEMY_WILL_ATTACK_THE_ENEMY"
    key = "KEY"
    ciphertext = cipher.encrypt(plaintext, key)

    print(f"Plaintext: {plaintext}")
    print(f"Key: {key} (length={len(key)})")
    print(f"Ciphertext: {ciphertext}")

    # Find repeated sequences
    print("\nRepeated sequences found:")
    sequences = find_repeated_sequences(ciphertext, min_length=3, min_count=2)
    for seq, count, positions in sequences[:10]:
        distances = [positions[i+1] - positions[i] for i in range(len(positions)-1)]
        print(f"  '{seq}' appears {count} times at positions {positions}, distances: {distances}")

    # Crack it
    cracker = VigenereCracker(language='english')
    found_key, decrypted = cracker.crack(ciphertext)

    print(f"\nCracked!")
    print(f"Found key: {found_key}")
    print(f"Plaintext: {decrypted}")


def example_longer_text():
    """Example with longer text for better analysis."""
    print("\n" + "="*70)
    print("EXAMPLE 5: Longer Text")
    print("="*70 + "\n")

    cipher = VigenereCipher()
    plaintext = """THE_VIGENERE_CIPHER_IS_A_METHOD_OF_ENCRYPTING_ALPHABETIC_TEXT_BY_USING_A_SERIES_OF_INTERWOVEN_CAESAR_CIPHERS_BASED_ON_THE_LETTERS_OF_A_KEYWORD"""
    key = "CRYPTO"
    ciphertext = cipher.encrypt(plaintext, key)

    print(f"Long message encrypted with key '{key}':")
    print(f"{ciphertext[:80]}...")
    print(f"(Total length: {len(ciphertext)} characters)")

    # Crack it
    cracker = VigenereCracker(language='english')

    print(f"\nAttempting to crack...")
    found_key, decrypted = cracker.crack(ciphertext, max_key_length=15)

    print(f"\nSuccess!")
    print(f"Found key: {found_key}")
    print(f"Plaintext: {decrypted[:80]}...")


def example_try_multiple_key_lengths():
    """Try multiple key lengths and show results."""
    print("\n" + "="*70)
    print("EXAMPLE 6: Try Multiple Key Lengths")
    print("="*70 + "\n")

    ciphertext = "RIJVSUYVJN"

    cracker = VigenereCracker(language='english')

    # Brute force different key lengths
    results = cracker.brute_force_key_lengths(ciphertext, max_key_length=8, top_results=5)

    print(f"Ciphertext: {ciphertext}")
    print(f"\nTop 5 Results:")
    print("-" * 70)

    for i, (key_length, key, plaintext, score) in enumerate(results, 1):
        print(f"{i}. Key='{key}' (len={key_length}) Score={score:.2f}")
        print(f"   {plaintext}")


def main():
    """Run all examples."""
    example_basic_crack()
    example_key_length_analysis()
    example_detailed_analysis()
    example_kasiski_with_repetitions()
    example_longer_text()
    example_try_multiple_key_lengths()


if __name__ == '__main__':
    main()
