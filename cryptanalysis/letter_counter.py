"""
Letter counter tool for verifying ciphertext length.

Useful when exercises specify exact letter counts like "check for 3537 letters".
"""

import re


def count_letters_only(text: str) -> int:
    """
    Count only letters (A-Z), ignoring spaces, numbers, and special characters.

    Args:
        text: Text to count

    Returns:
        Number of letters
    """
    letters = re.sub(r'[^A-Za-z]', '', text)
    return len(letters)


def count_all_chars(text: str) -> int:
    """
    Count all characters including spaces and special characters.

    Args:
        text: Text to count

    Returns:
        Total number of characters
    """
    return len(text)


def analyze_text_composition(text: str) -> dict:
    """
    Analyze the composition of the text.

    Args:
        text: Text to analyze

    Returns:
        Dictionary with various counts
    """
    letters_only = re.sub(r'[^A-Za-z]', '', text)
    digits = re.sub(r'[^0-9]', '', text)
    spaces = text.count(' ') + text.count('_')  # Count both space and underscore
    special = len(re.sub(r'[A-Za-z0-9\s_]', '', text))

    return {
        'total_chars': len(text),
        'letters': len(letters_only),
        'digits': len(digits),
        'spaces': spaces,
        'special_chars': special,
        'uppercase': sum(1 for c in text if c.isupper()),
        'lowercase': sum(1 for c in text if c.islower()),
    }


def verify_letter_count(text: str, expected: int, show_details: bool = True) -> bool:
    """
    Verify that text has exactly the expected number of letters.

    Args:
        text: Text to check
        expected: Expected letter count
        show_details: Whether to print details

    Returns:
        True if count matches, False otherwise
    """
    actual = count_letters_only(text)

    if show_details:
        print(f"Letter Count Verification:")
        print(f"  Expected: {expected}")
        print(f"  Actual:   {actual}")
        print(f"  Match:    {'✓ YES' if actual == expected else '✗ NO'}")

        if actual != expected:
            diff = actual - expected
            print(f"  Difference: {diff:+d} letters")

            if diff > 0:
                print(f"  → You have {abs(diff)} too many letters")
            else:
                print(f"  → You are missing {abs(diff)} letters")

    return actual == expected


def format_text_for_counting(text: str) -> str:
    """
    Format text to make it easier to count letters.

    Adds line numbers and character counts.

    Args:
        text: Text to format

    Returns:
        Formatted text with counts
    """
    lines = []
    letters_only = re.sub(r'[^A-Za-z]', '', text)

    # Break into chunks of 80 characters
    chunk_size = 80
    total_count = 0

    for i in range(0, len(letters_only), chunk_size):
        chunk = letters_only[i:i+chunk_size]
        chunk_len = len(chunk)
        total_count += chunk_len

        line_num = (i // chunk_size) + 1
        lines.append(f"{line_num:3d} [{total_count:5d}] {chunk}")

    return '\n'.join(lines)


if __name__ == '__main__':
    import sys

    if len(sys.argv) > 1:
        # Read from file or argument
        if sys.argv[1].endswith('.txt'):
            with open(sys.argv[1], 'r') as f:
                text = f.read()
        else:
            text = sys.argv[1]

        print("="*70)
        print("TEXT COMPOSITION ANALYSIS")
        print("="*70)

        composition = analyze_text_composition(text)

        print(f"\nTotal characters: {composition['total_chars']}")
        print(f"Letters only:     {composition['letters']}")
        print(f"Digits:           {composition['digits']}")
        print(f"Spaces/Underscores: {composition['spaces']}")
        print(f"Special chars:    {composition['special_chars']}")
        print(f"Uppercase:        {composition['uppercase']}")
        print(f"Lowercase:        {composition['lowercase']}")

        # Check if expected count was provided
        if len(sys.argv) > 2:
            expected = int(sys.argv[2])
            print(f"\n{'='*70}")
            verify_letter_count(text, expected)

        # Show formatted output
        if len(text) <= 500:
            print(f"\n{'='*70}")
            print("FORMATTED WITH COUNTS:")
            print(f"{'='*70}")
            print(format_text_for_counting(text))
    else:
        print("Usage:")
        print("  python letter_counter.py <text or file.txt> [expected_count]")
        print("\nExample:")
        print("  python letter_counter.py 'HELLO WORLD' 10")
        print("  python letter_counter.py ciphertext.txt 3537")
