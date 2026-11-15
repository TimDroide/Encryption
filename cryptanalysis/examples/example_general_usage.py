"""
Example: General cryptanalysis workflow.

Demonstrates the complete workflow for cracking unknown ciphers.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from cryptanalysis.cipher_identifier import CipherIdentifier
from cryptanalysis.analyzers import print_frequency_chart, TextAnalyzer
from ciphers.caesar import CaesarCipher
from ciphers.scytale import ScytaleCipher
from ciphers.vigenere import VigenereCipher


def example_unknown_cipher_workflow():
    """Complete workflow for unknown cipher."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Unknown Cipher Workflow")
    print("="*70 + "\n")

    # You receive a mysterious ciphertext
    ciphertext = "KHOOR_ZRUOG_WKLV_LV_D_VHFUHW"

    print("You received this ciphertext:")
    print(f"{ciphertext}\n")

    print("STEP 1: Initial Analysis")
    print("-" * 70)

    # Quick analysis
    analyzer = TextAnalyzer(ciphertext, language='english')
    print(f"IoC: {analyzer.index_of_coincidence():.4f} (English: ~0.067, Random: ~0.038)")
    print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
    print(f"Length: {len(ciphertext)} characters")

    # Show frequency chart
    print_frequency_chart(ciphertext, language='english')

    print("\nSTEP 2: Automatic Cipher Identification")
    print("-" * 70)

    # Use identifier to automatically detect and crack
    identifier = CipherIdentifier(language='english')
    identifier.identify_and_crack(ciphertext, top_attempts=2)


def example_comparison():
    """Compare different cipher types."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Comparing Cipher Characteristics")
    print("="*70 + "\n")

    plaintext = "THE_QUICK_BROWN_FOX_JUMPS_OVER_THE_LAZY_DOG"

    # Create different ciphertexts
    caesar = CaesarCipher()
    scytale = ScytaleCipher()
    vigenere = VigenereCipher()

    caesar_cipher = caesar.encrypt(plaintext, shift=7)
    scytale_cipher = scytale.encrypt(plaintext, rails=5)
    vigenere_cipher = vigenere.encrypt(plaintext, key="SECRET")

    print(f"Original: {plaintext}\n")

    # Analyze each
    ciphers = [
        ("Caesar (shift=7)", caesar_cipher),
        ("Scytale (rails=5)", scytale_cipher),
        ("Vigenere (key=SECRET)", vigenere_cipher),
    ]

    for name, ciphertext in ciphers:
        analyzer = TextAnalyzer(ciphertext, language='english')
        print(f"{name}:")
        print(f"  Ciphertext: {ciphertext}")
        print(f"  IoC: {analyzer.index_of_coincidence():.4f}")
        print(f"  Chi²: {analyzer.chi_squared():.2f}")
        print()


def example_mixed_challenges():
    """Handle multiple different challenges."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Multiple Challenges")
    print("="*70 + "\n")

    challenges = [
        ("Challenge A", "WKUHH_EOLQG_PLFH"),
        ("Challenge B", "TSYSETIHAUEC_MNRGLE"),
        ("Challenge C", "LXFOPVEFRNHR"),
    ]

    identifier = CipherIdentifier(language='english')

    for name, ciphertext in challenges:
        print(f"\n{'*'*70}")
        print(f"{name}: {ciphertext}")
        print('*'*70)

        # Quick identification
        identifications = identifier.identify(ciphertext)
        print(f"\nMost likely cipher: {identifications[0][0]} ({identifications[0][1]:.1f}% confidence)")
        print(f"Reason: {identifications[0][2]}")

        # Attempt crack
        identifier.identify_and_crack(ciphertext, top_attempts=1)


def example_statistical_analysis():
    """Deep statistical analysis."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Deep Statistical Analysis")
    print("="*70 + "\n")

    ciphertext = "WKH_TXLFN_EURZQ_IRA_MXPSV_RYHU_WKH_ODCB_GRJ"

    print(f"Analyzing: {ciphertext}\n")

    analyzer = TextAnalyzer(ciphertext, language='english')

    # Basic stats
    print("Basic Statistics:")
    print("-" * 70)
    print(f"Length: {analyzer.length} characters")
    print(f"Index of Coincidence: {analyzer.index_of_coincidence():.4f}")
    print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
    print(f"Common words found: {analyzer.common_word_count()}")
    print(f"Score: {analyzer.score():.2f}")

    # Frequency analysis
    print("\nLetter Frequencies:")
    print("-" * 70)
    freq = analyzer.frequency_analysis()
    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    for letter, percentage in sorted_freq[:10]:
        print(f"{letter}: {percentage:5.2f}%")

    # Bigrams
    print("\nTop Bigrams:")
    print("-" * 70)
    bigrams = analyzer.bigram_frequency()
    sorted_bigrams = sorted(bigrams.items(), key=lambda x: x[1], reverse=True)
    for bigram, count in sorted_bigrams[:10]:
        print(f"{bigram}: {count}")

    # Trigrams
    print("\nTop Trigrams:")
    print("-" * 70)
    trigrams = analyzer.trigram_frequency()
    sorted_trigrams = sorted(trigrams.items(), key=lambda x: x[1], reverse=True)
    for trigram, count in sorted_trigrams[:10]:
        print(f"{trigram}: {count}")


def example_language_comparison():
    """Compare English vs German analysis."""
    print("\n" + "="*70)
    print("EXAMPLE 5: Language Comparison")
    print("="*70 + "\n")

    # German ciphertext
    ciphertext = "GVH_AHVWH_KFHM_ZVB"  # "DER_WEISE_FUCHS_WAR" with Caesar shift=3

    print(f"Ciphertext: {ciphertext}\n")

    # Try with English
    print("Analysis with English profile:")
    print("-" * 70)
    eng_analyzer = TextAnalyzer(ciphertext, language='english')
    print(f"IoC: {eng_analyzer.index_of_coincidence():.4f} (Expected: {eng_analyzer.expected_ioc:.4f})")
    print(f"Chi²: {eng_analyzer.chi_squared():.2f}")
    print(f"Score: {eng_analyzer.score():.2f}")

    # Try with German
    print("\nAnalysis with German profile:")
    print("-" * 70)
    ger_analyzer = TextAnalyzer(ciphertext, language='german')
    print(f"IoC: {ger_analyzer.index_of_coincidence():.4f} (Expected: {ger_analyzer.expected_ioc:.4f})")
    print(f"Chi²: {ger_analyzer.chi_squared():.2f}")
    print(f"Score: {ger_analyzer.score():.2f}")

    print("\nNote: The language with the better IoC match and higher score is likely correct.")

    # Now crack with both
    print("\n" + "="*70)
    print("Cracking with German profile:")
    identifier = CipherIdentifier(language='german')
    identifier.identify_and_crack(ciphertext, top_attempts=1)


def main():
    """Run all examples."""
    example_unknown_cipher_workflow()
    example_comparison()
    example_mixed_challenges()
    example_statistical_analysis()
    example_language_comparison()


if __name__ == '__main__':
    main()
