"""
Template for custom cipher cracking challenges.

Copy this file and modify it for your specific challenge.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptanalysis.analyzers import TextAnalyzer, print_frequency_chart
from cryptanalysis.dictionary import DictionaryMatcher
from cryptanalysis.cipher_identifier import CipherIdentifier
from cryptanalysis.crackers.caesar_cracker import CaesarCracker
from cryptanalysis.crackers.scytale_cracker import ScytaleCracker
from cryptanalysis.crackers.vigenere_cracker import VigenereCracker


def analyze_ciphertext(ciphertext: str, language: str = 'english'):
    """
    Perform comprehensive analysis of the ciphertext.

    Args:
        ciphertext: The encrypted text to analyze
        language: Language to use ('english' or 'german')
    """
    print(f"\n{'='*70}")
    print(f"COMPREHENSIVE CIPHERTEXT ANALYSIS")
    print(f"{'='*70}\n")

    # Basic info
    print(f"Ciphertext: {ciphertext}")
    print(f"Length: {len(ciphertext)} characters\n")

    # Statistical analysis
    analyzer = TextAnalyzer(ciphertext, language=language)
    print(f"Index of Coincidence: {analyzer.index_of_coincidence():.4f}")
    print(f"  (English: ~0.0667, German: ~0.0762, Random: ~0.038)")
    print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
    print(f"  (Natural text: 20-40, Random: 400+)")
    print(f"Common words found: {analyzer.common_word_count()}")

    # Frequency analysis
    print_frequency_chart(ciphertext, language=language)

    # Bigrams
    bigrams = analyzer.bigram_frequency()
    if bigrams:
        print(f"\nTop 10 Bigrams:")
        sorted_bigrams = sorted(bigrams.items(), key=lambda x: x[1], reverse=True)[:10]
        for bigram, count in sorted_bigrams:
            print(f"  {bigram}: {count}")

    # Trigrams
    trigrams = analyzer.trigram_frequency()
    if trigrams:
        print(f"\nTop 10 Trigrams:")
        sorted_trigrams = sorted(trigrams.items(), key=lambda x: x[1], reverse=True)[:10]
        for trigram, count in sorted_trigrams:
            print(f"  {trigram}: {count}")


def attempt_automatic_identification(ciphertext: str, language: str = 'english'):
    """
    Attempt to automatically identify and crack the cipher.

    Args:
        ciphertext: The encrypted text
        language: Language to use ('english' or 'german')
    """
    identifier = CipherIdentifier(language=language)
    identifier.identify_and_crack(ciphertext, top_attempts=3)


def manual_cipher_attempts(ciphertext: str, language: str = 'english'):
    """
    Manually try specific cipher types.

    Args:
        ciphertext: The encrypted text
        language: Language to use ('english' or 'german')
    """
    print(f"\n{'='*70}")
    print(f"MANUAL CIPHER ATTEMPTS")
    print(f"{'='*70}\n")

    # Try Caesar
    print("Attempting Caesar cipher...")
    print("-" * 70)
    caesar = CaesarCracker(language=language)
    caesar.analyze_with_details(ciphertext, top_results=3)

    # Try Scytale
    print("\n" + "="*70)
    print("Attempting Scytale cipher...")
    print("-" * 70)
    scytale = ScytaleCracker(language=language)
    scytale.analyze_with_details(ciphertext, max_rails=20, top_results=3)

    # Try Vigenere
    print("\n" + "="*70)
    print("Attempting Vigenere cipher...")
    print("-" * 70)
    vigenere = VigenereCracker(language=language)
    vigenere.analyze_with_details(ciphertext, max_key_length=12, top_results=3)


def custom_analysis(ciphertext: str, language: str = 'english'):
    """
    Add your custom analysis here for specific challenges.

    Args:
        ciphertext: The encrypted text
        language: Language to use ('english' or 'german')
    """
    print(f"\n{'='*70}")
    print(f"CUSTOM ANALYSIS")
    print(f"{'='*70}\n")

    # Example: Try specific Caesar shifts you suspect
    print("Trying specific Caesar shifts...")
    caesar = CaesarCracker(language=language)
    for shift in [3, 7, 13]:  # Common shifts
        plaintext = caesar.cipher.decrypt(ciphertext, shift)
        analyzer = TextAnalyzer(plaintext, language=language)
        print(f"Shift {shift:2d}: {plaintext[:50]}... (Score: {analyzer.score():.1f})")

    # Example: Try specific Scytale rail counts
    print(f"\n{'-'*70}")
    print("Trying specific Scytale rails...")
    scytale = ScytaleCracker(language=language)
    for rails in [3, 4, 5]:  # Common rail counts
        plaintext = scytale.cipher.decrypt(ciphertext, rails)
        analyzer = TextAnalyzer(plaintext, language=language)
        print(f"Rails {rails}: {plaintext[:50]}... (Score: {analyzer.score():.1f})")

    # Example: Try specific Vigenere keys
    print(f"\n{'-'*70}")
    print("Trying specific Vigenere keys...")
    vigenere = VigenereCracker(language=language)
    for key in ['KEY', 'SECRET', 'CIPHER']:  # Words you suspect
        try:
            plaintext = vigenere.cipher.decrypt(ciphertext, key)
            analyzer = TextAnalyzer(plaintext, language=language)
            print(f"Key '{key}': {plaintext[:50]}... (Score: {analyzer.score():.1f})")
        except Exception:
            pass


def main():
    """
    Main function - modify this for your specific challenge.
    """
    # MODIFY THIS: Put your ciphertext here
    ciphertext = "YOUR_CIPHERTEXT_HERE"

    # MODIFY THIS: Choose language ('english' or 'german')
    language = 'english'

    # Step 1: Analyze the ciphertext
    analyze_ciphertext(ciphertext, language=language)

    # Step 2: Try automatic identification
    attempt_automatic_identification(ciphertext, language=language)

    # Step 3: Manual attempts (optional)
    # Uncomment if automatic identification doesn't work
    # manual_cipher_attempts(ciphertext, language=language)

    # Step 4: Custom analysis (optional)
    # Uncomment and modify for specific challenges
    # custom_analysis(ciphertext, language=language)


if __name__ == '__main__':
    main()
