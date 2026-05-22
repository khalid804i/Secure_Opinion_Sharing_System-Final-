
from ciphers.caesar import caesar_encrypt, caesar_decrypt
from ciphers.vigenere import vigenere_encrypt, vigenere_decrypt
from ciphers.aes_cipher import aes_encrypt, aes_decrypt

def menu():
    print("\n=== Secure Opinion Sharing System ===")
    print("1. Caesar Cipher")
    print("2. Vigenere Cipher")
    print("3. AES Encryption")
    print("4. Exit")

while True:
    menu()
    choice = input("Select option: ")

    if choice == "1":
        msg = input("Enter opinion: ")
        key = int(input("Enter shift key: "))
        enc = caesar_encrypt(msg, key)
        dec = caesar_decrypt(enc, key)
        print("Encrypted:", enc)
        print("Decrypted:", dec)

    elif choice == "2":
        msg = input("Enter opinion: ")
        key = input("Enter keyword: ")
        enc = vigenere_encrypt(msg, key)
        dec = vigenere_decrypt(enc, key)
        print("Encrypted:", enc)
        print("Decrypted:", dec)

    elif choice == "3":
        msg = input("Enter opinion: ")
        key = input("Enter 16/24/32 byte key: ")
        enc = aes_encrypt(msg, key)
        dec = aes_decrypt(enc, key)
        print("Encrypted:", enc)
        print("Decrypted:", dec)

    elif choice == "4":
        break
    else:
        print("Invalid option")
