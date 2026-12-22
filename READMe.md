# Secure File Encryption and Decryption System

## Project Description
The Secure File Encryption and Decryption System is a Python-based application developed as a Cryptography and Network Security (CNS) mini project. It allows users to encrypt files using a password and decrypt them using the correct password.

## Features
- Encrypt files using AES-256-GCM.
- Decrypt encrypted files using a password.
- Password-based key generation using Scrypt.
- Graphical User Interface using Tkinter.
- File selection through a file dialog.
- Show and hide password option.
- Prevents overwriting existing output files.
- Displays success and error messages.

## Technologies Used
- Python
- Tkinter
- Cryptography Library
- AES-256-GCM
- Scrypt Key Derivation Function

## How It Works
1. The user selects a file.
2. The user enters a password.
3. The application generates a cryptographic key using Scrypt and a random salt.
4. AES-256-GCM encrypts the selected file.
5. The encrypted file is saved with the `.enc` extension.
6. During decryption, the user selects the encrypted file and enters the correct password.
7. The application verifies and decrypts the file.
8. The restored file is saved with the `_decrypted` suffix.

## Installation
Install the required Python library:

```bash
python -m pip install -r requirements.txt
```

## How to Run
Open the project folder in VS Code and run:

```bash
python main.py
```

## Project Structure

```text
Secure_File_Encryption/
│
├── main.py
├── encryption.py
├── decryption.py
├── requirements.txt
├── README.md
├── sample.txt
└── sample.txt.enc
```

*The sample files are optional testing files.*

## Security Note
This project uses AES-256-GCM for authenticated encryption and Scrypt for password-based key derivation. It is an educational mini project and should be further tested and improved before being used to protect important or sensitive files.

## Author
V.Harini
T.Nandhini
T.Ruchitha
P.Revathi
V.Chaithra