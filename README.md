# Classical Cipher Encryption Tool

A Python implementation of classical encryption ciphers for educational purposes. This tool supports various historical ciphers used throughout history.

## Features

- **Text Normalization**: Automatically converts text to uppercase, removes punctuation, and replaces spaces with underscores
- **Multiple Ciphers**: Support for 6 classical cipher types
- **Interactive CLI**: Easy-to-use command-line interface
- **Programmatic API**: Use ciphers directly in your Python code
- **Clean Architecture**: Separation of concerns with modular design

## Supported Ciphers

### 1. Caesar Cipher
Shifts each letter by a fixed number of positions in the alphabet.

**Parameters**: `shift` (default: 3)

**Example**:
```python
from main import quick_encrypt, quick_decrypt

encrypted = quick_encrypt('caesar', 'Hello, World!', shift=5)
print(encrypted)  # Output: MJQQT_BTWQI

decrypted = quick_decrypt('caesar', 'MJQQT_BTWQI', shift=5)
print(decrypted)  # Output: HELLO_WORLD
```

### 2. Vigenère Cipher
Uses a keyword to perform multiple Caesar shifts based on the letters of the keyword.

**Parameters**: `key` (required)

**Example**:
```python
encrypted = quick_encrypt('vigenere', 'Secret Message', key='KEY')
print(encrypted)  # Output: CIORIX_WICCEKI

decrypted = quick_decrypt('vigenere', 'CIORIX_WICCEKI', key='KEY')
print(decrypted)  # Output: SECRET_MESSAGE
```

### 3. Beaufort Cipher
A reciprocal variant of the Vigenère cipher where encryption and decryption use the same process.

**Parameters**: `key` (required)

**Example**:
```python
encrypted = quick_encrypt('beaufort', 'Hello', key='KEY')
print(encrypted)  # Output: GCVRZ

decrypted = quick_decrypt('beaufort', 'GCVRZ', key='KEY')
print(decrypted)  # Output: HELLO
```

### 4. Scytale Cipher
Ancient Greek transposition cipher. Text is written in rows and read in columns.

**Parameters**: `rails` (required)

**Example**:
```python
encrypted = quick_encrypt('scytale', 'Hello World', rails=3)
print(encrypted)  # Output: HOLELWLOR_D

decrypted = quick_decrypt('scytale', 'HOLELWLOR_D', rails=3)
print(decrypted)  # Output: HELLO_WORLD
```

### 5. Permutation (Columnar Transposition) Cipher
Arranges plaintext in rows, then reads columns in an order determined by the key.

**Parameters**: `key` (required)

**Example**:
```python
encrypted = quick_encrypt('permutation', 'Hello World', key='KEY')
print(encrypted)  # Output: LWL_OEDHROL

decrypted = quick_decrypt('permutation', 'LWL_OEDHROL', key='KEY')
print(decrypted)  # Output: HELLO_WORLD
```

### 6. Polybius Square Cipher
Maps each letter to two-digit coordinates in a 5x5 grid (I and J share the same cell).

**Parameters**: None

**Example**:
```python
encrypted = quick_encrypt('polybius', 'Hello')
print(encrypted)  # Output: 2315313134

decrypted = quick_decrypt('polybius', '2315313134')
print(decrypted)  # Output: HELLO
```

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd Encryption
```

2. Ensure you have Python 3.6+ installed:
```bash
python --version
```

No external dependencies are required - the tool uses only Python standard library.

## Usage

### Interactive Mode

Run the interactive CLI:

```bash
python main.py
```

Follow the prompts to:
1. Choose encrypt or decrypt
2. Select a cipher
3. Enter your text
4. Provide cipher-specific parameters (shift, key, or rails)

### Programmatic Usage

Import and use the ciphers directly in your Python code:

```python
from ciphers.caesar import CaesarCipher
from ciphers.vigenere import VigenereCipher

# Using individual cipher classes
caesar = CaesarCipher()
encrypted = caesar.encrypt("Hello, World!", shift=7)
decrypted = caesar.decrypt(encrypted, shift=7)

# Using quick functions
from main import quick_encrypt, quick_decrypt

result = quick_encrypt('vigenere', 'Top Secret', key='CIPHER')
print(result)
```

### Using the Normalizer Separately

```python
from normalizer import TextNormalizer

normalizer = TextNormalizer()
normalized = normalizer.normalize("Hello, World! 123")
print(normalized)  # Output: HELLO_WORLD_

# Custom space replacement
normalizer = TextNormalizer(space_replacement="X")
normalized = normalizer.normalize("Hello World")
print(normalized)  # Output: HELLOXWORLD
```

## Project Structure

```
Encryption/
├── main.py                 # Main interface and CLI
├── normalizer.py          # Text normalization module
├── cipher_base.py         # Base class for all ciphers
├── ciphers/               # Cipher implementations
│   ├── __init__.py
│   ├── caesar.py          # Caesar cipher
│   ├── vigenere.py        # Vigenère cipher
│   ├── beaufort.py        # Beaufort cipher
│   ├── scytale.py         # Scytale cipher
│   ├── permutation.py     # Permutation cipher
│   └── polybius.py        # Polybius square cipher
└── README.md              # This file
```

## Architecture

The project follows **Separation of Concerns (SoC)** principles:

- **normalizer.py**: Handles text preprocessing independently
- **cipher_base.py**: Abstract base class defining the cipher interface
- **ciphers/**: Each cipher is implemented in its own module
- **main.py**: User interface layer, separated from cipher logic

Each cipher can be used independently without the CLI, and all share a common interface through the `CipherBase` abstract class.

## Educational Purpose

This tool is designed for educational purposes to understand classical cryptography. These ciphers are **not secure** for real-world encryption and should only be used for learning or historical study.

## Contributing

Feel free to add more classical ciphers or improve existing implementations. Some potential additions:
- Atbash cipher
- Playfair cipher
- Hill cipher
- Rail fence cipher
- Substitution cipher with custom alphabets

## License

This project is open source and available for educational use.
