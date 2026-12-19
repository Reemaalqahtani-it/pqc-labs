# Post-Quantum Cryptography Labs

Hands-on labs from my 16-week self-study program in Post-Quantum Cryptography (PQC).

## Lesson 2: AES-256-GCM

- `lab2.py`: Encrypts and decrypts a message with AES-256-GCM, then flips a single bit to show that tampering is detected (`InvalidTag`).

**What it demonstrates**

- **Confidentiality:** the ciphertext is unreadable without the key.
- **Integrity:** changing even one bit makes decryption fail.
- **Nonce uniqueness:** a fresh random nonce gives a different ciphertext every time.

**Key takeaway:** AES-256 remains secure against quantum attacks. What must be replaced is public-key cryptography (RSA, ECC), which NIST deprecates after 2030.

## How to run

```
pip install cryptography
python lab2.py
```

## Roadmap

- [x] Cryptography fundamentals and AES
- [ ] Hash functions, RSA and ECC
- [ ] Quantum computing and Shor's algorithm
- [ ] ML-KEM, ML-DSA and SLH-DSA (NIST FIPS 203/204/205)
- [ ] PQC readiness assessment project
