"""
Caesar cipher cracker using frequency analysis.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from ciphers.caesar import CaesarCipher
from cryptanalysis.analyzers import TextAnalyzer
from cryptanalysis.dictionary import DictionaryMatcher
from typing import List, Tuple


class CaesarCracker:
    """Brute-force and frequency analysis cracker for Caesar cipher."""

    def __init__(self, language: str = 'english'):
        """
        Initialize Caesar cracker.

        Args:
            language: Language to use for analysis ('english' or 'german')
        """
        self.cipher = CaesarCipher()
        self.language = language
        self.dictionary = DictionaryMatcher(language=language)

    def brute_force(self, ciphertext: str, top_results: int = 10) -> List[Tuple[int, float, str]]:
        """
        Try all 25 possible shifts and rank by score.

        Args:
            ciphertext: The encrypted text
            top_results: Number of top results to return

        Returns:
            List of (shift, score, plaintext) tuples, sorted by score (highest first)
        """
        results = []

        for shift in range(1, 26):
            plaintext = self.cipher.decrypt(ciphertext, shift)
            analyzer = TextAnalyzer(plaintext, language=self.language)

            # Combined score using multiple metrics
            text_score = analyzer.score()
            dict_score = self.dictionary.score(plaintext)

            # Weight: 60% text analysis, 40% dictionary
            combined_score = (text_score * 0.6) + (dict_score * 0.4)

            results.append((shift, combined_score, plaintext))

        # Sort by score (highest first)
        results.sort(key=lambda x: x[1], reverse=True)

        return results[:top_results]

    def crack(self, ciphertext: str) -> Tuple[int, str]:
        """
        Find the most likely shift value.

        Args:
            ciphertext: The encrypted text

        Returns:
            Tuple of (shift, plaintext)
        """
        results = self.brute_force(ciphertext, top_results=1)

        if not results:
            raise ValueError("Could not crack the cipher")

        return results[0][0], results[0][2]

    def frequency_attack(self, ciphertext: str) -> int:
        """
        Use frequency analysis to guess the shift.

        This assumes the most common letter in the ciphertext corresponds
        to the most common letter in the language (E for English, E for German).

        Args:
            ciphertext: The encrypted text

        Returns:
            Estimated shift value
        """
        analyzer = TextAnalyzer(ciphertext, language=self.language)
        freq = analyzer.frequency_analysis()

        if not freq:
            return 0

        # Find most common letter in ciphertext
        most_common = max(freq.items(), key=lambda x: x[1])[0]

        # Most common letter in language
        most_common_plain = 'E'  # Both English and German

        # Calculate shift
        shift = (ord(most_common) - ord(most_common_plain)) % 26

        return shift

    def analyze_with_details(self, ciphertext: str, top_results: int = 5) -> None:
        """
        Print detailed analysis of top candidates.

        Args:
            ciphertext: The encrypted text
            top_results: Number of results to display
        """
        results = self.brute_force(ciphertext, top_results=top_results)

        # Also get frequency-based guess
        freq_shift = self.frequency_attack(ciphertext)

        print(f"\n{'='*70}")
        print(f"CAESAR CIPHER ANALYSIS ({self.language.upper()})")
        print(f"{'='*70}")
        print(f"Ciphertext: {ciphertext[:60]}{'...' if len(ciphertext) > 60 else ''}")
        print(f"Frequency-based guess: Shift = {freq_shift}")
        print(f"\nTop {len(results)} Results:")
        print(f"{'='*70}\n")

        for i, (shift, score, plaintext) in enumerate(results, 1):
            analyzer = TextAnalyzer(plaintext, language=self.language)

            marker = " [FREQ GUESS]" if shift == freq_shift else ""
            print(f"#{i} - Shift: {shift}{marker} | Score: {score:.2f}")
            print(f"{'-'*70}")
            print(f"Plaintext: {plaintext[:80]}{'...' if len(plaintext) > 80 else ''}")
            print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
            print(f"IoC: {analyzer.index_of_coincidence():.4f} (Expected: {analyzer.expected_ioc:.4f})")
            print(f"Common Words: {analyzer.common_word_count()}")
            print(f"Dictionary Match: {self.dictionary.word_match_percentage(plaintext):.1f}%")
            print(f"{'-'*70}\n")

    def print_all_shifts(self, ciphertext: str) -> None:
        """
        Print all 25 possible shifts for manual inspection.

        Args:
            ciphertext: The encrypted text
        """
        print(f"\n{'='*70}")
        print(f"ALL CAESAR SHIFTS")
        print(f"{'='*70}")
        print(f"Ciphertext: {ciphertext[:60]}{'...' if len(ciphertext) > 60 else ''}")
        print(f"{'='*70}\n")

        for shift in range(1, 26):
            plaintext = self.cipher.decrypt(ciphertext, shift)
            print(f"Shift {shift:2d}: {plaintext[:70]}{'...' if len(plaintext) > 70 else ''}")


if __name__ == '__main__':
    # Example usage
    cracker = CaesarCracker(language='english')

    # Test with known ciphertext (shift=3)
    test_cipher = "KHOOR_ZRUOG"
    print(f"Cracking: {test_cipher}")

    shift, plaintext = cracker.crack(test_cipher)
    print(f"\nBest match:")
    print(f"Shift: {shift}")
    print(f"Plaintext: {plaintext}")

    # Show detailed analysis
    print("\n" + "="*70)
    cracker.analyze_with_details(test_cipher, top_results=3)
