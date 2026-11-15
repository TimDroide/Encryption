"""
Scytale cipher cracker using brute-force analysis.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from ciphers.scytale import ScytaleCipher
from cryptanalysis.analyzers import TextAnalyzer
from cryptanalysis.dictionary import DictionaryMatcher
from typing import List, Tuple


class ScytaleCracker:
    """Brute-force cracker for Scytale cipher."""

    def __init__(self, language: str = 'english'):
        """
        Initialize Scytale cracker.

        Args:
            language: Language to use for analysis ('english' or 'german')
        """
        self.cipher = ScytaleCipher()
        self.language = language
        self.dictionary = DictionaryMatcher(language=language)

    def brute_force(self, ciphertext: str, max_rails: int = None, top_results: int = 10) -> List[Tuple[int, float, str]]:
        """
        Try all possible rail counts and rank by score.

        Args:
            ciphertext: The encrypted text
            max_rails: Maximum number of rails to try (default: length of ciphertext)
            top_results: Number of top results to return

        Returns:
            List of (rails, score, plaintext) tuples, sorted by score (highest first)
        """
        text_length = len(ciphertext.replace(' ', ''))

        if max_rails is None:
            max_rails = min(text_length, 50)  # Reasonable limit

        results = []

        for rails in range(2, max_rails + 1):
            try:
                plaintext = self.cipher.decrypt(ciphertext, rails)
                analyzer = TextAnalyzer(plaintext, language=self.language)

                # Combined score using multiple metrics
                text_score = analyzer.score()
                dict_score = self.dictionary.score(plaintext)

                # Weight: 60% text analysis, 40% dictionary
                combined_score = (text_score * 0.6) + (dict_score * 0.4)

                results.append((rails, combined_score, plaintext))

            except Exception:
                # Skip invalid rail counts
                continue

        # Sort by score (highest first)
        results.sort(key=lambda x: x[1], reverse=True)

        return results[:top_results]

    def crack(self, ciphertext: str, max_rails: int = None) -> Tuple[int, str]:
        """
        Find the most likely decryption.

        Args:
            ciphertext: The encrypted text
            max_rails: Maximum number of rails to try

        Returns:
            Tuple of (rails, plaintext)
        """
        results = self.brute_force(ciphertext, max_rails=max_rails, top_results=1)

        if not results:
            raise ValueError("Could not crack the cipher")

        return results[0][0], results[0][2]

    def analyze_with_details(self, ciphertext: str, max_rails: int = None, top_results: int = 5) -> None:
        """
        Print detailed analysis of top candidates.

        Args:
            ciphertext: The encrypted text
            max_rails: Maximum number of rails to try
            top_results: Number of results to display
        """
        results = self.brute_force(ciphertext, max_rails=max_rails, top_results=top_results)

        print(f"\n{'='*70}")
        print(f"SCYTALE CIPHER ANALYSIS ({self.language.upper()})")
        print(f"{'='*70}")
        print(f"Ciphertext: {ciphertext[:60]}{'...' if len(ciphertext) > 60 else ''}")
        print(f"Trying {max_rails or 'all possible'} rail configurations...")
        print(f"\nTop {len(results)} Results:")
        print(f"{'='*70}\n")

        for i, (rails, score, plaintext) in enumerate(results, 1):
            analyzer = TextAnalyzer(plaintext, language=self.language)

            print(f"#{i} - Rails: {rails} | Score: {score:.2f}")
            print(f"{'-'*70}")
            print(f"Plaintext: {plaintext[:80]}{'...' if len(plaintext) > 80 else ''}")
            print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
            print(f"IoC: {analyzer.index_of_coincidence():.4f} (Expected: {analyzer.expected_ioc:.4f})")
            print(f"Common Words: {analyzer.common_word_count()}")
            print(f"Dictionary Match: {self.dictionary.word_match_percentage(plaintext):.1f}%")
            print(f"{'-'*70}\n")


if __name__ == '__main__':
    # Example usage
    cracker = ScytaleCracker(language='english')

    # Test with known ciphertext
    test_cipher = "HOLELWLOR_D"
    print(f"Cracking: {test_cipher}")

    rails, plaintext = cracker.crack(test_cipher)
    print(f"\nBest match:")
    print(f"Rails: {rails}")
    print(f"Plaintext: {plaintext}")

    # Show detailed analysis
    print("\n" + "="*70)
    cracker.analyze_with_details(test_cipher, top_results=3)
