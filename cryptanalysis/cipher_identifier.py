"""
Cipher identification tool using statistical analysis.

Attempts to identify which cipher was used based on ciphertext characteristics.
"""

import sys
import os
import re
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cryptanalysis.analyzers import TextAnalyzer
from cryptanalysis.crackers.caesar_cracker import CaesarCracker
from cryptanalysis.crackers.scytale_cracker import ScytaleCracker
from cryptanalysis.crackers.vigenere_cracker import VigenereCracker
from typing import List, Tuple, Dict


class CipherIdentifier:
    """Identify the type of cipher used."""

    def __init__(self, language: str = 'english'):
        """
        Initialize cipher identifier.

        Args:
            language: Language to use for analysis ('english' or 'german')
        """
        self.language = language
        self.analyzer = TextAnalyzer('', language=language)

    def analyze_characteristics(self, ciphertext: str) -> Dict[str, any]:
        """
        Analyze ciphertext characteristics.

        Args:
            ciphertext: The encrypted text

        Returns:
            Dictionary of characteristics
        """
        analyzer = TextAnalyzer(ciphertext, language=self.language)

        text = re.sub(r'[^A-Z]', '', ciphertext.upper())

        characteristics = {
            'length': len(text),
            'ioc': analyzer.index_of_coincidence(),
            'chi_squared': analyzer.chi_squared(),
            'common_words': analyzer.common_word_count(),
            'unique_chars': len(set(text)),
            'has_numbers': bool(re.search(r'\d', ciphertext)),
            'has_special': bool(re.search(r'[^A-Z\s]', ciphertext.upper())),
        }

        return characteristics

    def identify(self, ciphertext: str) -> List[Tuple[str, float, str]]:
        """
        Identify the most likely cipher type.

        Args:
            ciphertext: The encrypted text

        Returns:
            List of (cipher_name, confidence, reasoning) tuples, sorted by confidence
        """
        chars = self.analyze_characteristics(ciphertext)
        results = []

        ioc = chars['ioc']
        chi2 = chars['chi_squared']
        expected_ioc = self.analyzer.expected_ioc

        # Caesar Cipher Detection
        # High IoC (close to natural language), high chi-squared (wrong frequencies)
        if abs(ioc - expected_ioc) < 0.015:  # IoC close to natural language
            if chi2 > 50:  # But frequencies are wrong
                confidence = min(90, 100 - abs(ioc - expected_ioc) * 500)
                results.append((
                    'Caesar',
                    confidence,
                    f'IoC={ioc:.4f} is close to natural language, but letter frequencies are shifted (chi²={chi2:.1f})'
                ))

        # Vigenere Cipher Detection
        # Low IoC (polyalphabetic), high chi-squared
        if ioc < (expected_ioc - 0.01):  # Lower than natural language
            if chi2 > 50:
                confidence = min(85, (expected_ioc - ioc) * 800)
                results.append((
                    'Vigenere',
                    confidence,
                    f'IoC={ioc:.4f} is lower than natural language (polyalphabetic substitution)'
                ))

        # Scytale (Transposition) Cipher Detection
        # IoC should be close to natural language, chi-squared relatively low
        if abs(ioc - expected_ioc) < 0.01:
            if chi2 < 100:  # Frequencies preserved
                confidence = min(80, 100 - abs(ioc - expected_ioc) * 1000)
                results.append((
                    'Scytale',
                    confidence,
                    f'IoC={ioc:.4f} and chi²={chi2:.1f} suggest letter frequencies are preserved (transposition)'
                ))

        # Monoalphabetic Substitution (general)
        # High IoC, high chi-squared
        if abs(ioc - expected_ioc) < 0.02:
            if chi2 > 100:
                confidence = 70
                results.append((
                    'Monoalphabetic Substitution',
                    confidence,
                    f'IoC={ioc:.4f} suggests monoalphabetic, but not a simple Caesar (chi²={chi2:.1f})'
                ))

        # Beaufort Cipher Detection (similar to Vigenere)
        if ioc < (expected_ioc - 0.015):
            confidence = 60
            results.append((
                'Beaufort',
                confidence,
                f'IoC={ioc:.4f} suggests polyalphabetic cipher (Beaufort variant possible)'
            ))

        # Polybius Square Detection
        if chars['has_numbers']:
            confidence = 75
            results.append((
                'Polybius',
                confidence,
                'Ciphertext contains numbers (characteristic of Polybius square)'
            ))

        # Permutation Cipher Detection
        # Similar to transposition
        if abs(ioc - expected_ioc) < 0.015 and chi2 < 80:
            confidence = 65
            results.append((
                'Permutation',
                confidence,
                f'Character distribution preserved (IoC={ioc:.4f}, chi²={chi2:.1f})'
            ))

        # If no strong indicators
        if not results:
            results.append((
                'Unknown',
                50,
                'No clear indicators. Try manual analysis or check for complex polyalphabetic ciphers.'
            ))

        # Sort by confidence
        results.sort(key=lambda x: x[1], reverse=True)

        return results

    def identify_and_crack(self, ciphertext: str, top_attempts: int = 3) -> None:
        """
        Identify cipher type and attempt to crack it.

        Args:
            ciphertext: The encrypted text
            top_attempts: Number of cipher types to attempt
        """
        print(f"\n{'='*70}")
        print(f"CIPHER IDENTIFICATION AND CRACKING ({self.language.upper()})")
        print(f"{'='*70}")
        print(f"Ciphertext: {ciphertext[:60]}{'...' if len(ciphertext) > 60 else ''}\n")

        # Analyze characteristics
        chars = self.analyze_characteristics(ciphertext)
        print("Ciphertext Characteristics:")
        print(f"{'-'*70}")
        print(f"Length: {chars['length']} characters")
        print(f"Unique characters: {chars['unique_chars']}")
        print(f"Index of Coincidence: {chars['ioc']:.4f} (Expected: {self.analyzer.expected_ioc:.4f})")
        print(f"Chi-Squared: {chars['chi_squared']:.2f}")
        print(f"Contains numbers: {chars['has_numbers']}")
        print(f"Contains special chars: {chars['has_special']}")

        # Identify cipher type
        print(f"\nCipher Type Analysis:")
        print(f"{'-'*70}")

        identifications = self.identify(ciphertext)

        for i, (cipher_name, confidence, reasoning) in enumerate(identifications[:5], 1):
            print(f"{i}. {cipher_name:30s} Confidence: {confidence:5.1f}%")
            print(f"   {reasoning}")

        # Attempt to crack top candidates
        print(f"\n{'='*70}")
        print(f"ATTEMPTING TO CRACK TOP {top_attempts} CANDIDATES")
        print(f"{'='*70}\n")

        for cipher_name, confidence, _ in identifications[:top_attempts]:
            if cipher_name == 'Caesar':
                print(f"\nAttempting Caesar Cipher crack:")
                print(f"{'-'*70}")
                cracker = CaesarCracker(language=self.language)
                try:
                    shift, plaintext = cracker.crack(ciphertext)
                    print(f"Best result: Shift={shift}")
                    print(f"Plaintext: {plaintext[:80]}{'...' if len(plaintext) > 80 else ''}")

                    # Show top 3 candidates
                    results = cracker.brute_force(ciphertext, top_results=3)
                    print(f"\nTop 3 candidates:")
                    for i, (s, score, pt) in enumerate(results, 1):
                        print(f"  {i}. Shift={s:2d} Score={score:5.1f}: {pt[:50]}...")
                except Exception as e:
                    print(f"Error: {e}")

            elif cipher_name == 'Scytale':
                print(f"\nAttempting Scytale Cipher crack:")
                print(f"{'-'*70}")
                cracker = ScytaleCracker(language=self.language)
                try:
                    rails, plaintext = cracker.crack(ciphertext, max_rails=20)
                    print(f"Best result: Rails={rails}")
                    print(f"Plaintext: {plaintext[:80]}{'...' if len(plaintext) > 80 else ''}")

                    # Show top 3 candidates
                    results = cracker.brute_force(ciphertext, max_rails=20, top_results=3)
                    print(f"\nTop 3 candidates:")
                    for i, (r, score, pt) in enumerate(results, 1):
                        print(f"  {i}. Rails={r:2d} Score={score:5.1f}: {pt[:50]}...")
                except Exception as e:
                    print(f"Error: {e}")

            elif cipher_name == 'Vigenere' or cipher_name == 'Beaufort':
                print(f"\nAttempting Vigenere Cipher crack:")
                print(f"{'-'*70}")
                cracker = VigenereCracker(language=self.language)
                try:
                    key, plaintext = cracker.crack(ciphertext, max_key_length=12)
                    print(f"Best result: Key={key}")
                    print(f"Plaintext: {plaintext[:80]}{'...' if len(plaintext) > 80 else ''}")

                    # Show top 3 candidates
                    results = cracker.brute_force_key_lengths(ciphertext, max_key_length=12, top_results=3)
                    print(f"\nTop 3 candidates:")
                    for i, (kl, k, pt, score) in enumerate(results, 1):
                        print(f"  {i}. Key={k} (len={kl}) Score={score:5.1f}: {pt[:40]}...")
                except Exception as e:
                    print(f"Error: {e}")

            else:
                print(f"\nCipher type '{cipher_name}' - Manual cracking required")
                print(f"Try using specific cracker tools for this cipher type.")


if __name__ == '__main__':
    # Example usage
    identifier = CipherIdentifier(language='english')

    # Test with Caesar
    test_caesar = "KHOOR_ZRUOG"
    print("Testing with Caesar cipher:")
    identifier.identify_and_crack(test_caesar)

    print("\n" + "="*70 + "\n")

    # Test with Vigenere
    test_vigenere = "RIJVSUYVJN"
    print("Testing with Vigenere cipher:")
    identifier.identify_and_crack(test_vigenere)
