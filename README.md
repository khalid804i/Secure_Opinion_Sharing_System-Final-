# 🔐 Secure Opinion Sharing System

A Python application for encrypting and decrypting text using classical and modern cryptography — **Caesar Cipher**, **Vigenère Cipher**, and **AES**. Includes both a **Flask web interface** and a **CLI demo**, built as a hands-on project for learning how classical and modern encryption techniques work in practice.

---

## ✨ Features

- 🔑 **Encryption & Decryption** — Encode and decode messages using multiple cipher techniques
- 🧮 **Proper Key Usage** — Demonstrates correct key handling for each cipher type
- 🌐 **Flask Web Interface** — Browser-based UI for encrypting/decrypting opinions securely
- 💻 **CLI Demo** — Command-line simulation of secure opinion sharing between parties

---

## 🔒 Ciphers Implemented

| Cipher | Type | Description |
|---|---|---|
| Caesar Cipher | Classical | Shifts each letter by a fixed number of positions in the alphabet |
| Vigenère Cipher | Classical | Uses a repeating keyword to apply variable shifts, stronger than Caesar |
| AES | Modern | Advanced Encryption Standard — industry-standard symmetric encryption |

---

## 🛠️ Tech Stack

- **Language:** Python
- **Web Framework:** Flask
- **Encryption Library:** [PyCryptodome](https://pycryptodome.readthedocs.io/) for AES

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed


## 🗺️ Project Structure

```
├── app.py                # Flask web app entry point
├── main.py               # CLI demo entry point
├── ciphers/
│   ├── caesar_cipher.py    # Caesar cipher implementation
│   ├── vigenere_cipher.py  # Vigenère cipher implementation
│   └── aes_cipher.py       # AES encryption/decryption using PyCryptodome
├── templates/            # HTML templates for the Flask interface
├── static/                 # CSS/JS assets for the web interface
└── README.md
```

---

## 👤 Author

**Khalid Waleed**
[LinkedIn](https://linkedin.com/in/khalid-waleed5) · [GitHub](https://github.com/khalid804i) · kbw0005@gmail.com
