# Cryptanalysis Toolkit

Comprehensive tools for analyzing and cracking classical ciphers. Supports both English and German languages.

## Features

- **Statistical Analysis**: Frequency analysis, Index of Coincidence, Chi-Squared tests
- **Automated Cracking**: Brute-force crackers for Caesar, Scytale, and Vigenere ciphers
- **Cipher Identification**: Automatically identify which cipher was used
- **Multi-Language Support**: Works with English and German texts
- **Dictionary Matching**: Validates results using common word dictionaries

## Quick Start

### 1. Automatic Cipher Identification

Don't know which cipher was used? Let the tool figure it out:

```python
from cryptanalysis.cipher_identifier import CipherIdentifier

ciphertext = "KHOOR_ZRUOG"
identifier = CipherIdentifier(language='english')
identifier.identify_and_crack(ciphertext)
```

### 2. Caesar Cipher

```python
from cryptanalysis.crackers.caesar_cracker import CaesarCracker

cracker = CaesarCracker(language='english')
shift, plaintext = cracker.crack("KHOOR_ZRUOG")
print(f"Shift: {shift}, Plaintext: {plaintext}")
```

### 3. Scytale (Transposition) Cipher

```python
from cryptanalysis.crackers.scytale_cracker import ScytaleCracker

cracker = ScytaleCracker(language='english')
rails, plaintext = cracker.crack("HOLELWLOR_D", max_rails=20)
print(f"Rails: {rails}, Plaintext: {plaintext}")
```

### 4. Vigenere Cipher

```python
from cryptanalysis.crackers.vigenere_cracker import VigenereCracker

cracker = VigenereCracker(language='english')
key, plaintext = cracker.crack("RIJVSUYVJN")
print(f"Key: {key}, Plaintext: {plaintext}")
```

## Modules

### analyzers.py

Core text analysis tools:

- `TextAnalyzer`: Comprehensive statistical analysis
  - `frequency_analysis()`: Letter frequency percentages
  - `chi_squared()`: Chi-squared test against expected frequencies
  - `index_of_coincidence()`: IoC calculation
  - `common_word_count()`: Count common words
  - `score()`: Composite score for plaintext likelihood
  - `bigram_frequency()` / `trigram_frequency()`: N-gram analysis

- `print_frequency_chart()`: Visual frequency analysis
- `find_repeated_sequences()`: Find repeated patterns (for Kasiski examination)

**Example:**
```python
from cryptanalysis.analyzers import TextAnalyzer, print_frequency_chart

analyzer = TextAnalyzer("YOUR_TEXT_HERE", language='english')
print(f"IoC: {analyzer.index_of_coincidence():.4f}")
print(f"Chi²: {analyzer.chi_squared():.2f}")
print_frequency_chart("YOUR_TEXT_HERE", language='english')
```

### dictionary.py

Dictionary-based validation:

- `DictionaryMatcher`: Match text against common words
  - `word_match_percentage()`: % of words in dictionary
  - `word_count()`: Number of matched words
  - `is_likely_plaintext()`: Boolean check with threshold
  - `score()`: Dictionary-based score

**Example:**
```python
from cryptanalysis.dictionary import DictionaryMatcher

matcher = DictionaryMatcher(language='german')
print(f"Match: {matcher.word_match_percentage('HALLO WELT'):.1f}%")
```

### cipher_identifier.py

Automatic cipher identification:

- `CipherIdentifier`: Identify cipher type from ciphertext
  - `identify()`: Get ranked list of likely ciphers
  - `identify_and_crack()`: Identify and attempt to crack
  - `analyze_characteristics()`: Get ciphertext statistics

**Example:**
```python
from cryptanalysis.cipher_identifier import CipherIdentifier

identifier = CipherIdentifier(language='english')
results = identifier.identify("MYSTERIOUS_CIPHERTEXT")
for cipher, confidence, reason in results[:3]:
    print(f"{cipher}: {confidence:.1f}% - {reason}")
```

### Crackers

#### caesar_cracker.py

- `CaesarCracker`: Crack Caesar ciphers
  - `crack()`: Find best shift
  - `brute_force()`: Get ranked list of all shifts
  - `frequency_attack()`: Use frequency analysis
  - `analyze_with_details()`: Detailed analysis
  - `print_all_shifts()`: Show all 25 shifts

#### scytale_cracker.py

- `ScytaleCracker`: Crack Scytale ciphers
  - `crack()`: Find best rail count
  - `brute_force()`: Try all rail counts
  - `analyze_with_details()`: Detailed analysis

#### vigenere_cracker.py

- `VigenereCracker`: Crack Vigenere ciphers
  - `crack()`: Automatic key finding
  - `find_key_length()`: Determine key length (Kasiski + IoC)
  - `crack_with_key_length()`: Crack with known key length
  - `brute_force_key_lengths()`: Try multiple key lengths
  - `analyze_with_details()`: Detailed analysis

## Language Support

All tools support both English and German:

```python
# English (default)
cracker = CaesarCracker(language='english')

# German
cracker = CaesarCracker(language='german')
```

### Language Profiles Include:

- Letter frequency distributions
- Common word dictionaries
- Expected Index of Coincidence values

## Statistical Measures

### Index of Coincidence (IoC)

Measures how often letters repeat:
- **English**: ~0.0667
- **German**: ~0.0762
- **Random text**: ~0.038
- **Monoalphabetic substitution**: Preserved (~0.067)
- **Polyalphabetic (Vigenere)**: Lower (~0.04-0.05)

### Chi-Squared Test

Measures how well letter frequencies match expected:
- **Natural text**: 20-40
- **Random text**: 400+
- **Lower values = better match**

## Examples

See the `examples/` directory for detailed usage examples:

- `example_caesar_crack.py`: Caesar cipher examples
- `example_scytale_crack.py`: Scytale cipher examples
- `example_vigenere_crack.py`: Vigenere cipher examples
- `example_general_usage.py`: General workflow examples

Run examples:
```bash
python cryptanalysis/examples/example_caesar_crack.py
python cryptanalysis/examples/example_general_usage.py
```

## Template for Custom Challenges

Use `template_custom_crack.py` as a starting point for your own challenges:

```python
from cryptanalysis.cipher_identifier import CipherIdentifier

# Your ciphertext
ciphertext = "YOUR_CIPHERTEXT_HERE"

# Automatic analysis
identifier = CipherIdentifier(language='english')
identifier.identify_and_crack(ciphertext)
```

## Workflow for Unknown Ciphers

1. **Initial Analysis**: Check IoC and chi-squared
   ```python
   from cryptanalysis.analyzers import TextAnalyzer

   analyzer = TextAnalyzer(ciphertext, language='english')
   print(f"IoC: {analyzer.index_of_coincidence():.4f}")
   print(f"Chi²: {analyzer.chi_squared():.2f}")
   ```

2. **Identify Cipher Type**:
   ```python
   from cryptanalysis.cipher_identifier import CipherIdentifier

   identifier = CipherIdentifier(language='english')
   results = identifier.identify(ciphertext)
   ```

3. **Crack It**:
   ```python
   identifier.identify_and_crack(ciphertext, top_attempts=3)
   ```

## Tips

- **Short ciphertexts** (< 20 chars): Statistical analysis less reliable
- **Long ciphertexts** (> 100 chars): Better statistical analysis
- **No clear result**: Try both English and German language profiles
- **Multiple results**: Look for common words to identify correct plaintext
- **Vigenere difficult**: Needs longer text for accurate key length detection

## Advanced Usage

### Manual Key Length Analysis (Vigenere)

```python
from cryptanalysis.crackers.vigenere_cracker import VigenereCracker

cracker = VigenereCracker(language='english')

# Kasiski examination
kasiski = cracker.kasiski_examination(ciphertext)
print(f"Kasiski suggests: {kasiski[:5]}")

# IoC test
ioc_results = cracker.index_of_coincidence_test(ciphertext)
for length, ioc in ioc_results[:5]:
    print(f"Length {length}: IoC = {ioc:.4f}")
```

### Custom Scoring

```python
from cryptanalysis.analyzers import TextAnalyzer
from cryptanalysis.dictionary import DictionaryMatcher

analyzer = TextAnalyzer(plaintext, language='english')
matcher = DictionaryMatcher(language='english')

# Custom weighted score
custom_score = (analyzer.score() * 0.7) + (matcher.score(plaintext) * 0.3)
```

### Find Repeated Sequences

```python
from cryptanalysis.analyzers import find_repeated_sequences

sequences = find_repeated_sequences(ciphertext, min_length=3, min_count=2)
for seq, count, positions in sequences[:10]:
    print(f"'{seq}' appears {count} times at {positions}")
```

## Troubleshooting

**Q: Getting incorrect results?**
- Try both language profiles (English/German)
- Increase `max_rails` or `max_key_length` for brute force
- Check if text is long enough for statistical analysis

**Q: Vigenere key length detection failing?**
- Text might be too short (need 100+ characters for good results)
- Try `brute_force_key_lengths()` to manually check different lengths

**Q: No common words found?**
- Language profile might be wrong
- Cipher might not be correctly identified
- Try manual analysis with frequency charts

## Contributing

Feel free to add:
- More cipher crackers
- Additional language profiles
- Better scoring algorithms
- More comprehensive word dictionaries
