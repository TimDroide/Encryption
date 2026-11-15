"""
Example: Cracking Caesar cipher.

Demonstrates various ways to crack a Caesar cipher.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from cryptanalysis.crackers.caesar_cracker import CaesarCracker
from cryptanalysis.analyzers import print_frequency_chart


def example_basic_crack():
    """Basic Caesar cipher cracking."""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Caesar Crack")
    print("="*70 + "\n")

    # Create some test ciphertext (shift=7)
    ciphertext = "OLSSV_DVYSK_AOPZ_PZ_H_ZLJAYL_TLZZHNL"

    cracker = CaesarCracker(language='english')

    # Quick crack - get best result
    shift, plaintext = cracker.crack(ciphertext)

    print(f"Ciphertext: {ciphertext}")
    print(f"\nCracked!")
    print(f"Shift: {shift}")
    print(f"Plaintext: {plaintext}")


def example_show_all_shifts():
    """Show all possible shifts."""
    print("\n" + "="*70)
    print("EXAMPLE 2: Show All Shifts")
    print("="*70 + "\n")

    ciphertext = "KHOOR_ZRUOG"

    cracker = CaesarCracker(language='english')

    print("Showing all 25 possible shifts for visual inspection:")
    cracker.print_all_shifts(ciphertext)


def example_detailed_analysis():
    """Detailed analysis with scoring."""
    print("\n" + "="*70)
    print("EXAMPLE 3: Detailed Analysis")
    print("="*70 + "\n")

    ciphertext = "WKH_TXLFN_EURZQ_IRA_MXPSV_RYHU_WKH_ODCB_GRJ"

    cracker = CaesarCracker(language='english')

    # Show detailed analysis of top candidates
    cracker.analyze_with_details(ciphertext, top_results=5)


def example_frequency_analysis():
    """Use frequency analysis method."""
    print("\n" + "="*70)
    print("EXAMPLE 4: Frequency Analysis Method")
    print("="*70 + "\n")

    ciphertext = "KHOOR_ZRUOG"

    cracker = CaesarCracker(language='english')

    # Get shift guess from frequency analysis
    freq_shift = cracker.frequency_attack(ciphertext)

    print(f"Ciphertext: {ciphertext}")
    print(f"\nFrequency analysis suggests shift: {freq_shift}")

    # Decrypt with that shift
    plaintext = cracker.cipher.decrypt(ciphertext, freq_shift)
    print(f"Plaintext: {plaintext}")

    # Show frequency chart
    print_frequency_chart(ciphertext, language='english')


def example_german_text():
    """Example with German text."""
    print("\n" + "="*70)
    print("EXAMPLE 5: German Text")
    print("="*70 + "\n")

    # German ciphertext (shift=5)
    ciphertext = "MJHSJ_XFHWJYJ_SFHWMNHMY"

    cracker = CaesarCracker(language='german')

    shift, plaintext = cracker.crack(ciphertext)

    print(f"Ciphertext: {ciphertext}")
    print(f"\nCracked with German language profile!")
    print(f"Shift: {shift}")
    print(f"Plaintext: {plaintext}")

    # Show detailed analysis
    cracker.analyze_with_details(ciphertext, top_results=3)


def main():
    """Run all examples."""
    example_basic_crack()
    example_show_all_shifts()
    example_detailed_analysis()
    example_frequency_analysis()
    example_german_text()


if __name__ == '__main__':
    main()
