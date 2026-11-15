"""
Beaufort cipher cracker.

The Beaufort cipher is reciprocal and similar to Vigenere but uses (K - P) mod 26.
Uses similar techniques as Vigenere cracker (Kasiski + IoC).
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from ciphers.beaufort import BeaufortCipher
from cryptanalysis.analyzers import TextAnalyzer, find_repeated_sequences
from cryptanalysis.dictionary import DictionaryMatcher
from typing import List, Tuple
import re
from collections import Counter


class BeaufortCracker:
    """Cracker for Beaufort cipher using frequency analysis."""

    def __init__(self, language: str = 'english'):
        """
        Initialize Beaufort cracker.

        Args:
            language: Language to use for analysis ('english' or 'german')
        """
        self.cipher = BeaufortCipher()
        self.language = language
        self.dictionary = DictionaryMatcher(language=language)
        self.analyzer = TextAnalyzer('', language=language)

    def kasiski_examination(self, ciphertext: str, min_seq_length: int = 3) -> List[int]:
        """Find likely key lengths using Kasiski examination."""
        text = re.sub(r'[^A-Z]', '', ciphertext.upper())
        repeated = find_repeated_sequences(text, min_length=min_seq_length, min_count=2)

        if not repeated:
            return []

        distances = []
        for seq, count, positions in repeated:
            for i in range(len(positions) - 1):
                distance = positions[i + 1] - positions[i]
                distances.append(distance)

        if not distances:
            return []

        factor_counts = Counter()
        for distance in distances:
            for i in range(2, min(distance + 1, 30)):
                if distance % i == 0:
                    factor_counts[i] += 1

        likely_lengths = [length for length, _ in factor_counts.most_common(10)]
        return likely_lengths

    def index_of_coincidence_test(self, ciphertext: str, max_key_length: int = 20) -> List[Tuple[int, float]]:
        """Find likely key lengths using Index of Coincidence."""
        text = re.sub(r'[^A-Z]', '', ciphertext.upper())
        results = []

        expected_ioc = self.analyzer.expected_ioc

        for key_length in range(1, min(max_key_length + 1, len(text))):
            columns = [''] * key_length
            for i, char in enumerate(text):
                columns[i % key_length] += char

            ioc_values = []
            for column in columns:
                if len(column) > 1:
                    analyzer = TextAnalyzer(column, language=self.language)
                    ioc_values.append(analyzer.index_of_coincidence())

            if ioc_values:
                avg_ioc = sum(ioc_values) / len(ioc_values)
                score = 1.0 - abs(avg_ioc - expected_ioc)
                results.append((key_length, avg_ioc, score))

        results.sort(key=lambda x: x[2], reverse=True)
        return [(length, ioc) for length, ioc, _ in results]

    def find_key_length(self, ciphertext: str, max_length: int = 20) -> int:
        """Determine most likely key length."""
        kasiski_lengths = self.kasiski_examination(ciphertext)
        ioc_results = self.index_of_coincidence_test(ciphertext, max_key_length=max_length)

        if kasiski_lengths and ioc_results:
            top_ioc_lengths = [length for length, _ in ioc_results[:5]]
            for length in kasiski_lengths:
                if length in top_ioc_lengths:
                    return length

        if ioc_results:
            return ioc_results[0][0]

        if kasiski_lengths:
            return kasiski_lengths[0]

        return 3

    def break_column(self, column_text: str) -> Tuple[int, str, float]:
        """
        Break a single column (reverse Caesar).

        For Beaufort: C = (K - P) mod 26, so P = (K - C) mod 26
        This means we're looking for the key letter K.

        Args:
            column_text: Text from one column

        Returns:
            Tuple of (key_value, decrypted_text, score)
        """
        best_key = 0
        best_score = float('-inf')
        best_text = column_text

        for key_val in range(26):
            # Decrypt this column
            decrypted = ''
            for char in column_text:
                if char.isalpha():
                    # Beaufort decryption: P = (K - C) mod 26
                    char_val = ord(char) - ord('A')
                    plain_val = (key_val - char_val) % 26
                    decrypted += chr(plain_val + ord('A'))
                else:
                    decrypted += char

            # Score using frequency analysis
            analyzer = TextAnalyzer(decrypted, language=self.language)
            # Use negative chi-squared (lower is better)
            score = -analyzer.chi_squared()

            if score > best_score:
                best_score = score
                best_key = key_val
                best_text = decrypted

        return best_key, best_text, best_score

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
            key_val, _, _ = self.break_column(column)
            key += chr(key_val + ord('A'))

        # Decrypt with found key
        plaintext = self.cipher.decrypt(ciphertext, key)

        return key, plaintext

    def crack(self, ciphertext: str, max_key_length: int = 20) -> Tuple[str, str]:
        """
        Automatically crack the Beaufort cipher.

        Args:
            ciphertext: The encrypted text
            max_key_length: Maximum key length to try

        Returns:
            Tuple of (key, plaintext)
        """
        key_length = self.find_key_length(ciphertext, max_length=max_key_length)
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
        print(f"BEAUFORT CIPHER ANALYSIS ({self.language.upper()})")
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

            # Replace _ with space for preview
            preview = plaintext[:80].replace('_', ' ')
            print(f"Plaintext: {preview}{'...' if len(plaintext) > 80 else ''}")
            print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
            print(f"IoC: {analyzer.index_of_coincidence():.4f} (Expected: {analyzer.expected_ioc:.4f})")
            print(f"Common Words: {analyzer.common_word_count()}")
            print(f"Dictionary Match: {self.dictionary.word_match_percentage(plaintext):.1f}%")
            print(f"{'-'*70}\n")


if __name__ == '__main__':
    # Example usage
    cracker = BeaufortCracker(language='german')

    # Test with German ciphertext
    test_cipher = "GCVRZ"  # "HELLO" with key "KEY"
    print(f"Cracking: {test_cipher}")

    key, plaintext = cracker.crack(test_cipher)
    print(f"\nBest match:")
    print(f"Key: {key}")
    print(f"Plaintext: {plaintext}")
