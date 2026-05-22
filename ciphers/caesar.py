# ciphers/caesar.py

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # only letters
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    # Decrypt is just encrypt with negative shift
    return encrypt(text, -shift)
