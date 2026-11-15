# Cryptanalysis Toolkit - Quick Start Guide

## Installation

No installation needed! Just import and use.

## 5-Minute Tutorial

### 1. Crack a Caesar Cipher (Unknown Shift)

```python
from cryptanalysis.crackers.caesar_cracker import CaesarCracker

# You have this ciphertext and don't know the shift
ciphertext = "KHOOR_ZRUOG"

# Create cracker
cracker = CaesarCracker(language='english')

# Automatic crack - finds best shift
shift, plaintext = cracker.crack(ciphertext)

print(f"Shift: {shift}")        # Output: Shift: 3
print(f"Plaintext: {plaintext}") # Output: Plaintext: HELLO_WORLD
```

**Show all 25 shifts:**
```python
cracker.print_all_shifts(ciphertext)
```

**Detailed analysis:**
```python
cracker.analyze_with_details(ciphertext, top_results=5)
```

---

### 2. Crack a Scytale Cipher (Unknown Rails)

```python
from cryptanalysis.crackers.scytale_cracker import ScytaleCracker

# Unknown number of rails
ciphertext = "HLWLEOODL_R"

cracker = ScytaleCracker(language='english')

# Try up to 20 rails
rails, plaintext = cracker.crack(ciphertext, max_rails=20)

print(f"Rails: {rails}")        # Output: Rails: 3
print(f"Plaintext: {plaintext}") # Output: Plaintext: HELLO_WORLD
```

---

### 3. Crack a Vigenere Cipher (Unknown Key)

```python
from cryptanalysis.crackers.vigenere_cracker import VigenereCracker

# Unknown key
ciphertext = "RIJVSUYVJN"

cracker = VigenereCracker(language='english')

# Automatically finds key length and key
key, plaintext = cracker.crack(ciphertext, max_key_length=12)

print(f"Key: {key}")            # Output: Key: KEY (or similar)
print(f"Plaintext: {plaintext}") # Output: Plaintext: HELLOWORLD
```

---

### 4. Unknown Cipher Type? Auto-Identify!

```python
from cryptanalysis.cipher_identifier import CipherIdentifier

# Don't know what cipher was used?
ciphertext = "MYSTERIOUS_CIPHER_TEXT_HERE"

identifier = CipherIdentifier(language='english')

# Automatically identify and crack
identifier.identify_and_crack(ciphertext, top_attempts=3)
```

This will:
1. Analyze the ciphertext statistically
2. Identify the most likely cipher types
3. Attempt to crack the top 3 candidates
4. Show you the results

---

### 5. Detailed Statistical Analysis

```python
from cryptanalysis.analyzers import TextAnalyzer, print_frequency_chart

ciphertext = "YOUR_CIPHER_HERE"

# Create analyzer
analyzer = TextAnalyzer(ciphertext, language='english')

# Get statistics
print(f"IoC: {analyzer.index_of_coincidence():.4f}")
print(f"Chi-Squared: {analyzer.chi_squared():.2f}")
print(f"Common Words: {analyzer.common_word_count()}")
print(f"Score: {analyzer.score():.2f}")

# Visual frequency chart
print_frequency_chart(ciphertext, language='english')
```

---

## Language Support

All tools support English and German:

```python
# English (default)
cracker = CaesarCracker(language='english')

# German
cracker = CaesarCracker(language='german')
```

---

## Complete Workflow for Unknown Cipher

```python
from cryptanalysis.cipher_identifier import CipherIdentifier
from cryptanalysis.analyzers import TextAnalyzer, print_frequency_chart

# Your mysterious ciphertext
ciphertext = "PUT_YOUR_CIPHERTEXT_HERE"

# Step 1: Basic analysis
print("=== Initial Analysis ===")
analyzer = TextAnalyzer(ciphertext, language='english')
print(f"Length: {len(ciphertext)}")
print(f"IoC: {analyzer.index_of_coincidence():.4f}")
print(f"  (English: ~0.067, German: ~0.076, Random: ~0.038)")
print(f"Chi²: {analyzer.chi_squared():.2f}")
print(f"  (Natural: 20-40, Random: 400+)")

# Step 2: Frequency chart
print_frequency_chart(ciphertext, language='english')

# Step 3: Auto-identify and crack
print("\n=== Attempting Auto-Crack ===")
identifier = CipherIdentifier(language='english')
identifier.identify_and_crack(ciphertext, top_attempts=3)
```

---

## Tips for Success

### Short Texts (< 30 characters)
- Statistical analysis is less reliable
- Try multiple language profiles
- Manually check top results

### Long Texts (> 100 characters)
- Statistical analysis very reliable
- Vigenere key detection works better
- More common words for validation

### No Clear Result?
1. Try both English and German language profiles
2. Check if special characters are interfering
3. Try manual cipher-specific crackers
4. Look for patterns in the ciphertext

### Vigenere Key Detection
- Needs at least 50-100 characters for good results
- Repeated plaintext helps (Kasiski examination)
- Try `brute_force_key_lengths()` if automatic fails

---

## Common Issues

**Q: Results look wrong?**
```python
# Try the other language
cracker = CaesarCracker(language='german')  # instead of 'english'
```

**Q: Multiple similar results?**
```python
# Show more candidates
results = cracker.brute_force(ciphertext, top_results=10)
for shift, score, plaintext in results:
    print(f"{shift}: {plaintext} (score: {score:.2f})")
```

**Q: Vigenere not working?**
```python
# Manually try different key lengths
for key_length in [3, 4, 5, 6]:
    key, plaintext = cracker.crack_with_key_length(ciphertext, key_length)
    print(f"Length {key_length}: {key} -> {plaintext[:50]}")
```

---

## Next Steps

- See `README.md` for complete documentation
- Check `examples/` directory for detailed examples
- Use `template_custom_crack.py` for your own challenges
- Experiment with different scoring weights

---

## Quick Reference

```python
# Import all tools
from cryptanalysis.crackers.caesar_cracker import CaesarCracker
from cryptanalysis.crackers.scytale_cracker import ScytaleCracker
from cryptanalysis.crackers.vigenere_cracker import VigenereCracker
from cryptanalysis.cipher_identifier import CipherIdentifier
from cryptanalysis.analyzers import TextAnalyzer, print_frequency_chart

# Caesar: brute force all shifts
shift, plaintext = CaesarCracker().crack(ciphertext)

# Scytale: brute force all rails
rails, plaintext = ScytaleCracker().crack(ciphertext, max_rails=20)

# Vigenere: auto-detect key
key, plaintext = VigenereCracker().crack(ciphertext)

# Unknown: auto-identify
CipherIdentifier().identify_and_crack(ciphertext)

# Analysis: statistics
TextAnalyzer(text).score()
```

Happy cracking! 🔓
