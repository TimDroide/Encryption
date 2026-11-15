"""
Core text analysis tools for cryptanalysis.

Provides frequency analysis, scoring functions, and statistical measures.
"""

import re
from collections import Counter
from typing import Dict, List, Tuple


# English letter frequencies (from actual text analysis)
ENGLISH_FREQ = {
    'E': 12.70, 'T': 9.06, 'A': 8.17, 'O': 7.51, 'I': 6.97,
    'N': 6.75, 'S': 6.33, 'H': 6.09, 'R': 5.99, 'D': 4.25,
    'L': 4.03, 'C': 2.78, 'U': 2.76, 'M': 2.41, 'W': 2.36,
    'F': 2.23, 'G': 2.02, 'Y': 1.97, 'P': 1.93, 'B': 1.29,
    'V': 0.98, 'K': 0.77, 'J': 0.15, 'X': 0.15, 'Q': 0.10,
    'Z': 0.07
}

# German letter frequencies (from actual text analysis)
GERMAN_FREQ = {
    'E': 17.40, 'N': 9.78, 'I': 7.55, 'S': 7.27, 'R': 7.00,
    'A': 6.51, 'T': 6.15, 'D': 5.08, 'H': 4.76, 'U': 4.35,
    'L': 3.44, 'C': 3.06, 'G': 3.01, 'M': 2.53, 'O': 2.51,
    'B': 1.89, 'W': 1.89, 'F': 1.66, 'K': 1.21, 'Z': 1.13,
    'P': 0.79, 'V': 0.67, 'J': 0.27, 'Y': 0.04, 'X': 0.03,
    'Q': 0.02
}

# Common English words for quick validation
ENGLISH_COMMON_WORDS = {
    'THE', 'BE', 'TO', 'OF', 'AND', 'A', 'IN', 'THAT', 'HAVE', 'I',
    'IT', 'FOR', 'NOT', 'ON', 'WITH', 'HE', 'AS', 'YOU', 'DO', 'AT',
    'THIS', 'BUT', 'HIS', 'BY', 'FROM', 'THEY', 'WE', 'SAY', 'HER', 'SHE',
    'OR', 'AN', 'WILL', 'MY', 'ONE', 'ALL', 'WOULD', 'THERE', 'THEIR', 'WHAT'
}

# Common German words for quick validation
GERMAN_COMMON_WORDS = {
    'DER', 'DIE', 'DAS', 'UND', 'IN', 'ZU', 'DEN', 'VON', 'IST', 'MIT',
    'DES', 'SICH', 'AUF', 'NICHT', 'EINE', 'ALS', 'AUCH', 'ES', 'AN', 'WERDEN',
    'AUS', 'ER', 'HAT', 'DASS', 'SIE', 'NACH', 'WIRD', 'BEI', 'EINER', 'UM',
    'AM', 'SIND', 'NOCH', 'WIE', 'EINEM', 'ODER', 'ICH', 'ABER', 'DIESER',
    'SEIN', 'WURDE', 'EINES', 'FUR', 'KANN', 'ALLE', 'SEINE', 'IHRE', 'WENN'
}

# Language profiles
LANGUAGE_PROFILES = {
    'english': {
        'freq': ENGLISH_FREQ,
        'words': ENGLISH_COMMON_WORDS,
        'ioc': 0.0667,  # Typical English IoC
    },
    'german': {
        'freq': GERMAN_FREQ,
        'words': GERMAN_COMMON_WORDS,
        'ioc': 0.0762,  # Typical German IoC (slightly higher than English)
    }
}


class TextAnalyzer:
    """Comprehensive text analysis for cryptanalysis."""

    def __init__(self, text: str, language: str = 'english'):
        """
        Initialize analyzer with text.

        Args:
            text: Text to analyze
            language: Language to use for analysis ('english' or 'german')
        """
        self.text = text.upper()
        self.letters_only = re.sub(r'[^A-Z]', '', self.text)
        self.length = len(self.letters_only)

        # Set language profile
        if language not in LANGUAGE_PROFILES:
            raise ValueError(f"Unsupported language: {language}. Use 'english' or 'german'")

        self.language = language
        self.profile = LANGUAGE_PROFILES[language]
        self.expected_freq = self.profile['freq']
        self.common_words = self.profile['words']
        self.expected_ioc = self.profile['ioc']

    def frequency_analysis(self) -> Dict[str, float]:
        """
        Calculate letter frequencies as percentages.

        Returns:
            Dictionary of letter -> percentage (0-100)
        """
        if self.length == 0:
            return {}

        counts = Counter(self.letters_only)
        return {
            letter: (count / self.length * 100)
            for letter, count in counts.items()
        }

    def chi_squared(self) -> float:
        """
        Calculate chi-squared statistic against expected language frequencies.

        Lower values indicate text matches the expected language better.
        Typical natural text: 20-40
        Random text: 400+

        Returns:
            Chi-squared value
        """
        if self.length == 0:
            return float('inf')

        observed_freq = self.frequency_analysis()
        chi2 = 0.0

        for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            expected = self.expected_freq.get(letter, 0.01)
            observed = observed_freq.get(letter, 0)
            chi2 += ((observed - expected) ** 2) / expected

        return chi2

    def index_of_coincidence(self) -> float:
        """
        Calculate Index of Coincidence (IoC).

        English text: ~0.065-0.070
        Random text: ~0.038
        Monoalphabetic substitution: ~0.065-0.070
        Polyalphabetic (Vigenere): closer to 0.038

        Returns:
            IoC value
        """
        if self.length <= 1:
            return 0.0

        counts = Counter(self.letters_only)
        ioc = sum(count * (count - 1) for count in counts.values())
        ioc /= (self.length * (self.length - 1))

        return ioc

    def common_word_count(self) -> int:
        """
        Count occurrences of common words in the selected language.

        Returns:
            Number of common words found
        """
        words = self.text.split()
        return sum(1 for word in words if word in self.common_words)

    def bigram_frequency(self) -> Dict[str, int]:
        """
        Count bigram (two-letter pair) frequencies.

        Useful for identifying patterns.

        Returns:
            Dictionary of bigram -> count
        """
        if self.length < 2:
            return {}

        bigrams = [
            self.letters_only[i:i+2]
            for i in range(len(self.letters_only) - 1)
        ]
        return dict(Counter(bigrams))

    def trigram_frequency(self) -> Dict[str, int]:
        """
        Count trigram (three-letter group) frequencies.

        Returns:
            Dictionary of trigram -> count
        """
        if self.length < 3:
            return {}

        trigrams = [
            self.letters_only[i:i+3]
            for i in range(len(self.letters_only) - 2)
        ]
        return dict(Counter(trigrams))

    def score(self) -> float:
        """
        Generate composite score for how language-like the text is.

        Higher scores = more likely to be correct plaintext.

        Returns:
            Composite score (0-100+)
        """
        if self.length == 0:
            return 0.0

        # Chi-squared component (lower is better, so invert)
        chi2 = self.chi_squared()
        chi2_score = max(0, 100 - chi2)

        # IoC component (closer to expected IoC is better)
        ioc = self.index_of_coincidence()
        ioc_score = max(0, 100 - abs(ioc - self.expected_ioc) * 1000)

        # Common words component
        word_score = self.common_word_count() * 10

        # Weighted composite
        total = (chi2_score * 0.4) + (ioc_score * 0.3) + (word_score * 0.3)

        return total


def english_frequency_score(text: str, language: str = 'english') -> float:
    """
    Quick scoring function for text language-likeness.

    Args:
        text: Text to score
        language: Language to use ('english' or 'german')

    Returns:
        Score (higher = more language-like)
    """
    analyzer = TextAnalyzer(text, language=language)
    return analyzer.score()


def index_of_coincidence(text: str) -> float:
    """
    Quick IoC calculation.

    Args:
        text: Text to analyze

    Returns:
        Index of Coincidence value
    """
    analyzer = TextAnalyzer(text)
    return analyzer.index_of_coincidence()


def print_frequency_chart(text: str, language: str = 'english') -> None:
    """
    Print a visual frequency analysis chart.

    Args:
        text: Text to analyze
        language: Language to use ('english' or 'german')
    """
    analyzer = TextAnalyzer(text, language=language)
    freq = analyzer.frequency_analysis()

    print(f"\nLetter Frequency Analysis ({language.capitalize()}):")
    print("-" * 50)

    # Sort by frequency
    sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    for letter, percentage in sorted_freq:
        bar_length = int(percentage * 2)  # Scale for display
        bar = '█' * bar_length
        expected = analyzer.expected_freq.get(letter, 0)
        diff = percentage - expected
        print(f"{letter}: {bar} {percentage:5.2f}% (Expected: {expected:5.2f}%, Diff: {diff:+5.2f}%)")

    print(f"\nChi-Squared: {analyzer.chi_squared():.2f}")
    print(f"Index of Coincidence: {analyzer.index_of_coincidence():.4f} (Expected: {analyzer.expected_ioc:.4f})")
    print(f"Common Words Found: {analyzer.common_word_count()}")


def find_repeated_sequences(text: str, min_length: int = 3, min_count: int = 2) -> List[Tuple[str, int, List[int]]]:
    """
    Find repeated sequences in ciphertext.

    Useful for Vigenere key length analysis (Kasiski examination).

    Args:
        text: Text to analyze
        min_length: Minimum sequence length to look for
        min_count: Minimum number of repetitions

    Returns:
        List of (sequence, count, positions)
    """
    text = re.sub(r'[^A-Z]', '', text.upper())
    sequences = {}

    for length in range(min_length, len(text) // 2):
        for i in range(len(text) - length + 1):
            seq = text[i:i+length]
            if seq not in sequences:
                sequences[seq] = []
            sequences[seq].append(i)

    # Filter by count
    repeated = [
        (seq, len(positions), positions)
        for seq, positions in sequences.items()
        if len(positions) >= min_count
    ]

    # Sort by count, then length
    repeated.sort(key=lambda x: (x[1], len(x[0])), reverse=True)

    return repeated[:20]  # Return top 20
