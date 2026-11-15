"""
Vigenere cipher cracker using Kasiski examination and Index of Coincidence.
"""

import sys
import os
import re
from collections import Counter
from math import gcd
from functools import reduce
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from ciphers.vigenere import VigenereCipher
from cryptanalysis.analyzers import TextAnalyzer, find_repeated_sequences
from cryptanalysis.dictionary import DictionaryMatcher
from typing import List, Tuple, Dict


class VigenereCracker:
    """Advanced cracker for Vigenere cipher."""

    def __init__(self, language: str = 'english'):
        """
        Initialize Vigenere cracker.

        Args:
            language: Language to use for analysis ('english' or 'german')
        """
        self.cipher = VigenereCipher()
        self.language = language
        self.dictionary = DictionaryMatcher(language=language)
        self.analyzer = TextAnalyzer('', language=language)

    def kasiski_examination(self, ciphertext: str, min_seq_length: int = 3) -> List[int]:
        """
        Use Kasiski examination to find likely key lengths.

        Finds repeated sequences and calculates GCD of distances between them.

        Args:
            ciphertext: The encrypted text
            min_seq_length: Minimum sequence length to look for

        Returns:
            List of likely key lengths, sorted by likelihood
        """
        text = re.sub(r'[^A-Z]', '', ciphertext.upper())
        repeated = find_repeated_sequences(text, min_length=min_seq_length, min_count=2)

        if not repeated:
            return []

        # Calculate distances between repetitions
        distances = []
        for seq, count, positions in repeated:
            for i in range(len(positions) - 1):
                distance = positions[i + 1] - positions[i]
                distances.append(distance)

        if not distances:
            return []

        # Find factors of distances
        factor_counts = Counter()

        for distance in distances:
            # Get all factors of this distance
            for i in range(2, min(distance + 1, 30)):  # Check up to 30
                if distance % i == 0:
                    factor_counts[i] += 1

        # Return factors sorted by frequency
        likely_lengths = [length for length, _ in factor_counts.most_common(10)]

        return likely_lengths

    def index_of_coincidence_test(self, ciphertext: str, max_key_length: int = 20) -> List[Tuple[int, float]]:
        """
        Use Index of Coincidence to find likely key lengths.

        For each possible key length, split text into columns and calculate
        average IoC. Higher IoC indicates likely key length.

        Args:
            ciphertext: The encrypted text
            max_key_length: Maximum key length to test

        Returns:
            List of (key_length, avg_ioc) tuples, sorted by IoC (highest first)
        """
        text = re.sub(r'[^A-Z]', '', ciphertext.upper())
        results = []

        expected_ioc = self.analyzer.expected_ioc

        for key_length in range(1, min(max_key_length + 1, len(text))):
            # Split into columns
            columns = [''] * key_length
            for i, char in enumerate(text):
                columns[i % key_length] += char

            # Calculate average IoC for columns
            ioc_values = []
            for column in columns:
                if len(column) > 1:
                    analyzer = TextAnalyzer(column, language=self.language)
                    ioc_values.append(analyzer.index_of_coincidence())

            if ioc_values:
                avg_ioc = sum(ioc_values) / len(ioc_values)
                # Score based on closeness to expected IoC
                score = 1.0 - abs(avg_ioc - expected_ioc)
                results.append((key_length, avg_ioc, score))

        # Sort by score (highest first)
        results.sort(key=lambda x: x[2], reverse=True)

        return [(length, ioc) for length, ioc, _ in results]

    def find_key_length(self, ciphertext: str, max_length: int = 20) -> int:
        """
        Determine most likely key length using both methods.

        Args:
            ciphertext: The encrypted text
            max_length: Maximum key length to consider

        Returns:
            Most likely key length
        """
        # Try Kasiski first
        kasiski_lengths = self.kasiski_examination(ciphertext)

        # Try IoC test
        ioc_results = self.index_of_coincidence_test(ciphertext, max_key_length=max_length)

        # Combine results - prefer lengths that appear in both
        if kasiski_lengths and ioc_results:
            # Check if any Kasiski result is in top IoC results
            top_ioc_lengths = [length for length, _ in ioc_results[:5]]

            for length in kasiski_lengths:
                if length in top_ioc_lengths:
                    return length

        # If no overlap, trust IoC test
        if ioc_results:
            return ioc_results[0][0]

        # Fallback to Kasiski
        if kasiski_lengths:
            return kasiski_lengths[0]

        # Last resort: assume short key
        return 3

    def break_column(self, column_text: str) -> Tuple[int, str, float]:
        """
        Break a single column (Caesar cipher).

        Args:
            column_text: Text from one column

        Returns:
            Tuple of (shift, decrypted_text, score)
        """
        best_shift = 0
        best_score = float('-inf')
        best_text = column_text

        for shift in range(26):
            # Decrypt this column
            decrypted = ''
            for char in column_text:
                if char.isalpha():
                    shifted = chr(((ord(char) - ord('A') - shift) % 26) + ord('A'))
                    decrypted += shifted
                else:
                    decrypted += char

            # Score it
            analyzer = TextAnalyzer(decrypted, language=self.language)
            score = analyzer.chi_squared()

            # Lower chi-squared is better
            if score < best_score or best_score == float('-inf'):
                best_score = score
                best_shift = shift
                best_text = decrypted

        return best_shift, best_text, best_score

    def crack_with_key_length(self, ciphertext: str, key_length: int) -> Tuple[str, str]:
        """
        Crack the cipher given a known key length.

        Args:
            ciphertext: The encrypted text
            key_length: The key length to use

        Returns:
            Tuple of (key, plaintext)
        """
        text = re.sub(r'[^A-Z]', '', ciphertext.upper())

        # Split into columns
        columns = [''] * key_length
        for i, char in enumerate(text):
            columns[i % key_length] += char

        # Break each column
        key = ''
        for column in columns:
            shift, _, _ = self.break_column(column)
            # Convert shift to key letter
            key += chr((shift % 26) + ord('A'))

        # Decrypt with found key
        plaintext = self.cipher.decrypt(ciphertext, key)

        return key, plaintext

    def crack(self, ciphertext: str, max_key_length: int = 20) -> Tuple[str, str]:
        """
        Automatically crack the Vigenere cipher.

        Args:
            ciphertext: The encrypted text
            max_key_length: Maximum key length to try

        Returns:
            Tuple of (key, plaintext)
        """
        # Find key length
        key_length = self.find_key_length(ciphertext, max_length=max_key_length)

        # Crack with that length
        key, plaintext = self.crack_with_key_length(ciphertext, key_length)

        return key, plaintext

    def brute_force_key_lengths(self, ciphertext: str, max_key_length: int = 15, top_results: int = 5) -> List[Tuple[int, str, str, float]]:
        """
        Try multiple key lengths and rank results.

        Args:
            ciphertext: The encrypted text
            max_key_length: Maximum key length to try
            top_results: Number of top results to return

        Returns:
            List of (key_length, key, plaintext, score) tuples
        """
        results = []

        for key_length in range(1, max_key_length + 1):
            try:
                key, plaintext = self.crack_with_key_length(ciphertext, key_length)

                # Score the plaintext
                analyzer = TextAnalyzer(plaintext, language=self.language)
                text_score = analyzer.score()
                dict_score = self.dictionary.score(plaintext)
                combined_score = (text_score * 0.6) + (dict_score * 0.4)

                results.append((key_length, key, plaintext, combined_score))

            except Exception:
                continue

        # Sort by score
        results.sort(key=lambda x: x[3], reverse=True)

        return results[:top_results]

    def analyze_with_details(self, ciphertext: str, max_key_length: int = 15, top_results: int = 3) -> None:
        """
        Print detailed analysis of the cipher.

        Args:
            ciphertext: The encrypted text
            max_key_length: Maximum key length to consider
            top_results: Number of results to display
        """
        print(f"\n{'='*70}")
        print(f"VIGENERE CIPHER ANALYSIS ({self.language.upper()})")
        print(f"{'='*70}")
        print(f"Ciphertext: {ciphertext[:60]}{'...' if len(ciphertext) > 60 else ''}")

        # Show key length analysis
        print(f"\nKey Length Analysis:")
        print(f"{'-'*70}")

        kasiski = self.kasiski_examination(ciphertext)
        ioc_results = self.index_of_coincidence_test(ciphertext, max_key_length=max_key_length)

        print(f"Kasiski Examination suggests: {kasiski[:5] if kasiski else 'N/A'}")
        print(f"IoC Test top results:")
        for length, ioc in ioc_results[:5]:
            print(f"  Length {length}: IoC = {ioc:.4f}")

        estimated_length = self.find_key_length(ciphertext, max_length=max_key_length)
        print(f"\nEstimated key length: {estimated_length}")

        # Try multiple key lengths
        print(f"\nTrying multiple key lengths...")
        results = self.brute_force_key_lengths(ciphertext, max_key_length=max_key_length, top_results=top_results)

        print(f"\nTop {len(results)} Results:")
        print(f"{'='*70}\n")

        for i, (key_length, key, plaintext, score) in enumerate(results, 1):
            analyzer = TextAnalyzer(plaintext, language=self.language)

            print(f"#{i} - Key Length: {key_length} | Key: {key} | Score: {score:.2f}")
            print(f"{'-'*70}")
            print(f"Plaintext: {plaintext[:80]}{'...' if len(plaintext) > 80 else ''}")
            print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
            print(f"IoC: {analyzer.index_of_coincidence():.4f} (Expected: {analyzer.expected_ioc:.4f})")
            print(f"Common Words: {analyzer.common_word_count()}")
            print(f"Dictionary Match: {self.dictionary.word_match_percentage(plaintext):.1f}%")
            print(f"{'-'*70}\n")


if __name__ == '__main__':
    # Example usage
    cracker = VigenereCracker(language='english')

    # Test with known ciphertext (key="KEY")
    test_cipher = "RIJVSUYVJN"
    print(f"Cracking: {test_cipher}")

    key, plaintext = cracker.crack(test_cipher)
    print(f"\nBest match:")
    print(f"Key: {key}")
    print(f"Plaintext: {plaintext}")

    # Show detailed analysis
    print("\n" + "="*70)
    cracker.analyze_with_details(test_cipher)
