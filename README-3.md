
# File Protection Utility

## Project Overview
A Python-based File Protection Utility that encrypts and decrypts files using password-based security.

## Technologies Used
- Python
- Cryptography Library
- Fernet Encryption
- PBKDF2HMAC
- SHA-256

## Features
- Password-based file encryption.
- Password-based file decryption.
- Random 16-byte salt.
- PBKDF2HMAC with SHA-256.
- 600,000 iterations.
- Wrong password detection.
- SHA-256 hash verification.

## Installation
```bash
pip install cryptography
```

## How to Run

### Encrypt Text File
```bash
python file_protection.py encrypt original.txt encrypted.txt
```

### Decrypt Text File
```bash
python file_protection.py decrypt encrypted.txt decrypted.txt
```

### Encrypt Image
```bash
python file_protection.py encrypt photo.jpg encrypted_photo.bin
```

### Decrypt Image
```bash
python file_protection.py decrypt encrypted_photo.bin decrypted_photo.jpg
```


## SHA-256 Hash Comparison

SHA-256 hashing was used to verify the integrity of the original and decrypted files.

### Text File Verification
Command used:
```bash
python file_protection.py hash original.txt
python file_protection.py hash decrypted.txt
```

Result: PASS

The original and decrypted text file hashes matched successfully.

### Image File Verification
Command used:
```bash
python file_protection.py hash photo.jpg
python file_protection.py hash decrypted_photo.jpg
```

Result: PASS

The original and decrypted image file hashes matched successfully.

### Final Verification
- Text file: Original and decrypted hashes matched.
- Image file: Original and decrypted hashes matched.
- Both decrypted files are identical to their original files.


## Testing Results
1. Text file encryption: Successful.
2. Text file decryption: Successful.
3. Image file encryption: Successful.
4. Image file decryption: Successful.
5. Wrong password test: Successful.
6. Text file SHA-256 comparison: Matched.
7. Image file SHA-256 comparison: Matched.

## Security
- No password is stored in the source code.
- No encryption key is stored in the source code.
- A random 16-byte salt is generated for every encryption.
- PBKDF2HMAC uses SHA-256 with 600,000 iterations.
- Wrong password does not create an output file.

## Conclusion
The File Protection Utility successfully encrypts and decrypts text and image files using password-based Fernet encryption.

SHA-256 hash comparison verifies that the decrypted files are identical to their original files.

The project demonstrates password-based encryption, secure key derivation, error handling, and file integrity verification.
