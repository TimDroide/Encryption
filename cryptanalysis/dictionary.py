"""
Dictionary-based text validation for cryptanalysis.
Supports English and German languages.
"""

import re
from typing import Set, List


# Expanded English word list for better matching
COMMON_ENGLISH_WORDS = {
    # Articles, pronouns, prepositions
    'THE', 'A', 'AN', 'I', 'YOU', 'HE', 'SHE', 'IT', 'WE', 'THEY',
    'ME', 'HIM', 'HER', 'US', 'THEM', 'MY', 'YOUR', 'HIS', 'ITS', 'OUR', 'THEIR',
    'IN', 'ON', 'AT', 'TO', 'FOR', 'WITH', 'BY', 'FROM', 'OF', 'ABOUT',
    'AS', 'INTO', 'THROUGH', 'OVER', 'UNDER', 'BETWEEN', 'DURING',

    # Common verbs
    'BE', 'IS', 'ARE', 'WAS', 'WERE', 'BEEN', 'BEING', 'AM',
    'HAVE', 'HAS', 'HAD', 'HAVING',
    'DO', 'DOES', 'DID', 'DONE', 'DOING',
    'WILL', 'WOULD', 'SHALL', 'SHOULD', 'CAN', 'COULD', 'MAY', 'MIGHT', 'MUST',
    'SAY', 'SAID', 'GET', 'MAKE', 'GO', 'KNOW', 'TAKE', 'SEE', 'COME', 'THINK',
    'LOOK', 'WANT', 'GIVE', 'USE', 'FIND', 'TELL', 'ASK', 'WORK', 'SEEM', 'FEEL',
    'TRY', 'LEAVE', 'CALL', 'KEEP', 'LET', 'BEGIN', 'HELP', 'SHOW', 'HEAR',

    # Common adjectives
    'GOOD', 'NEW', 'FIRST', 'LAST', 'LONG', 'GREAT', 'LITTLE', 'OWN', 'OTHER',
    'OLD', 'RIGHT', 'BIG', 'HIGH', 'DIFFERENT', 'SMALL', 'LARGE', 'NEXT', 'EARLY',
    'YOUNG', 'IMPORTANT', 'FEW', 'PUBLIC', 'BAD', 'SAME', 'ABLE',

    # Common nouns
    'TIME', 'PERSON', 'YEAR', 'WAY', 'DAY', 'THING', 'MAN', 'WORLD', 'LIFE', 'HAND',
    'PART', 'CHILD', 'EYE', 'WOMAN', 'PLACE', 'WORK', 'WEEK', 'CASE', 'POINT', 'GOVERNMENT',
    'COMPANY', 'NUMBER', 'GROUP', 'PROBLEM', 'FACT', 'DOOR', 'WATER', 'HOUSE', 'NIGHT',

    # Common adverbs
    'NOT', 'NOW', 'VERY', 'JUST', 'ALSO', 'ONLY', 'WELL', 'THEN', 'SO', 'EVEN',
    'MORE', 'MOST', 'MUCH', 'THERE', 'HERE', 'WHERE', 'WHEN', 'HOW', 'WHY', 'WHAT',
    'OUT', 'UP', 'DOWN', 'BACK', 'NEVER', 'ALWAYS', 'OFTEN', 'SOMETIMES',

    # Conjunctions
    'AND', 'BUT', 'OR', 'BECAUSE', 'WHILE', 'ALTHOUGH', 'THOUGH', 'IF', 'THAN',
    'THAT', 'WHICH', 'WHO', 'WHOM', 'WHOSE', 'WHAT', 'WHEN', 'WHERE',

    # Other common words
    'YES', 'NO', 'ONE', 'TWO', 'THREE', 'ALL', 'BOTH', 'EACH', 'EVERY', 'SOME',
    'ANY', 'MANY', 'FEW', 'SEVERAL', 'ANOTHER', 'SUCH', 'THIS', 'THAT', 'THESE', 'THOSE',
}

# Expanded German word list
COMMON_GERMAN_WORDS = {
    # Articles, pronouns
    'DER', 'DIE', 'DAS', 'DEN', 'DEM', 'DES', 'EIN', 'EINE', 'EINER', 'EINEM', 'EINEN', 'EINES',
    'ICH', 'DU', 'ER', 'SIE', 'ES', 'WIR', 'IHR', 'MICH', 'DICH', 'IHN', 'UNS', 'EUCH',
    'MEIN', 'MEINE', 'DEIN', 'DEINE', 'SEIN', 'SEINE', 'IHRE', 'UNSER', 'UNSERE', 'EUER', 'EURE',

    # Prepositions
    'IN', 'AN', 'AUF', 'AUS', 'BEI', 'MIT', 'NACH', 'VON', 'ZU', 'VOR', 'UBER', 'UNTER',
    'DURCH', 'FUR', 'GEGEN', 'OHNE', 'UM', 'ZWISCHEN', 'HINTER', 'NEBEN',

    # Common verbs
    'SEIN', 'IST', 'SIND', 'WAR', 'WAREN', 'GEWESEN',
    'HABEN', 'HAT', 'HATTE', 'HATTEN', 'GEHABT',
    'WERDEN', 'WIRD', 'WURDE', 'WURDEN', 'GEWORDEN',
    'MACHEN', 'MACHT', 'MACHTE', 'GEMACHT',
    'GEHEN', 'GEHT', 'GING', 'GEGANGEN',
    'KOMMEN', 'KOMMT', 'KAM', 'GEKOMMEN',
    'SAGEN', 'SAGT', 'SAGTE', 'GESAGT',
    'GEBEN', 'GIBT', 'GAB', 'GEGEBEN',
    'SEHEN', 'SIEHT', 'SAH', 'GESEHEN',
    'WISSEN', 'WEISS', 'WUSSTE', 'GEWUSST',
    'KONNEN', 'KANN', 'KONNTE', 'GEKONNT',
    'MUSSEN', 'MUSS', 'MUSSTE', 'GEMUSST',
    'WOLLEN', 'WILL', 'WOLLTE', 'GEWOLLT',
    'SOLLEN', 'SOLL', 'SOLLTE', 'GESOLLT',

    # Common adjectives
    'GROSS', 'GROSSE', 'KLEIN', 'KLEINE', 'GUT', 'GUTE', 'NEU', 'NEUE', 'ALT', 'ALTE',
    'JUNG', 'JUNGE', 'LANG', 'LANGE', 'KURZ', 'KURZE', 'HOCH', 'HOHE', 'TIEF', 'TIEFE',
    'VIEL', 'VIELE', 'WENIG', 'WENIGE', 'ANDER', 'ANDERE', 'ERST', 'ERSTE', 'LETZT', 'LETZTE',

    # Common nouns
    'ZEIT', 'JAHR', 'TAG', 'MANN', 'FRAU', 'KIND', 'MENSCH', 'LEBEN', 'WELT', 'HAUS',
    'HAND', 'AUGE', 'KOPF', 'ARBEIT', 'TEIL', 'LAND', 'STADT', 'STELLE', 'WORT', 'FRAGE',
    'NAME', 'ENDE', 'FALL', 'WEISE', 'SEITE', 'RAUM', 'WASSER', 'NACHT', 'STUNDE', 'PLATZ',

    # Conjunctions and adverbs
    'UND', 'ODER', 'ABER', 'DENN', 'WEIL', 'WENN', 'DASS', 'OB', 'ALS', 'WIE',
    'NICHT', 'NOCH', 'NUR', 'AUCH', 'SEHR', 'SCHON', 'MEHR', 'VIEL', 'HIER', 'DA',
    'DORT', 'JETZT', 'DANN', 'IMMER', 'HEUTE', 'GESTERN', 'MORGEN', 'WIEDER', 'EINMAL',
    'NIE', 'NIEMALS', 'MANCHMAL', 'OFT', 'BALD', 'LANGE', 'JA', 'NEIN', 'DOCH',

    # Numbers
    'EINS', 'ZWEI', 'DREI', 'VIER', 'FUNF', 'SECHS', 'SIEBEN', 'ACHT', 'NEUN', 'ZEHN',
    'ELF', 'ZWOLF', 'ZWANZIG', 'DREISSIG', 'HUNDERT', 'TAUSEND',

    # Other common words
    'ALLE', 'ALLES', 'JEDER', 'JEDE', 'JEDES', 'VIELE', 'EINIGE', 'BEIDE', 'SELBST',
    'WELCHE', 'WELCHER', 'WELCHES', 'SOLCHE', 'SOLCHER', 'SOLCHES',
}


class DictionaryMatcher:
    """Match text against dictionary for validation."""

    def __init__(self, language: str = 'english', custom_words: Set[str] = None):
        """
        Initialize dictionary matcher.

        Args:
            language: Language to use ('english' or 'german')
            custom_words: Optional set of additional words to check
        """
        if language == 'english':
            self.words = COMMON_ENGLISH_WORDS.copy()
        elif language == 'german':
            self.words = COMMON_GERMAN_WORDS.copy()
        else:
            raise ValueError(f"Unsupported language: {language}. Use 'english' or 'german'")

        self.language = language

        if custom_words:
            self.words.update(w.upper() for w in custom_words)

    def word_match_percentage(self, text: str) -> float:
        """
        Calculate percentage of words that are in dictionary.

        Args:
            text: Text to check

        Returns:
            Percentage of matched words (0-100)
        """
        words = re.findall(r'[A-Z]+', text.upper())

        if not words:
            return 0.0

        matched = sum(1 for word in words if word in self.words)
        return (matched / len(words)) * 100

    def word_count(self, text: str) -> int:
        """
        Count number of dictionary words found.

        Args:
            text: Text to check

        Returns:
            Number of matched words
        """
        words = re.findall(r'[A-Z]+', text.upper())
        return sum(1 for word in words if word in self.words)

    def find_words(self, text: str) -> List[str]:
        """
        Find all dictionary words in text.

        Args:
            text: Text to search

        Returns:
            List of matched words
        """
        words = re.findall(r'[A-Z]+', text.upper())
        return [word for word in words if word in self.words]

    def is_likely_plaintext(self, text: str, threshold: float = 50.0) -> bool:
        """
        Determine if text is likely valid plaintext.

        Args:
            text: Text to check
            threshold: Minimum percentage of words that should match (default 50%)

        Returns:
            True if likely plaintext
        """
        return self.word_match_percentage(text) >= threshold

    def score(self, text: str) -> float:
        """
        Generate score based on dictionary matches.

        Args:
            text: Text to score

        Returns:
            Score (0-100+)
        """
        match_pct = self.word_match_percentage(text)
        word_count = self.word_count(text)

        # Boost score for longer texts with many matches
        boost = min(word_count / 10, 2.0)

        return match_pct * boost
