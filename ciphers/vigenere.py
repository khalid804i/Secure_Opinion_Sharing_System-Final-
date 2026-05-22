# ciphers/vigenere.py

def encrypt(text, key):
    result = ""
    key = key.upper()  # normalize key
    j = 0
    for char in text:
        if char.isalpha():
            # preserve case
            if char.isupper():
                base = ord('A')
                shift = ord(key[j % len(key)]) - ord('A')
                result += chr((ord(char) - base + shift) % 26 + base)
            else:
                base = ord('a')
                shift = ord(key[j % len(key)]) - ord('A')
                result += chr((ord(char) - base + shift) % 26 + base)
            j += 1  # increment key index only for letters
        else:
            result += char
    return result

def decrypt(text, key):
    result = ""
    key = key.upper()
    j = 0
    for char in text:
        if char.isalpha():
            # preserve case
            if char.isupper():
                base = ord('A')
                shift = ord(key[j % len(key)]) - ord('A')
                result += chr((ord(char) - base - shift + 26) % 26 + base)
            else:
                base = ord('a')
                shift = ord(key[j % len(key)]) - ord('A')
                result += chr((ord(char) - base - shift + 26) % 26 + base)
            j += 1
        else:
            result += char
    return result
