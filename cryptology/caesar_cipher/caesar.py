# from caesar_decrypt_known_key import
import sys

from caesar_decrypt_cryptanalytically import (
    decryptCaesarCHIsquared,
    decryptCaesarCryptanalysis,
)
from caesar_decrypt_known_key import decryptCaesar
from caesar_decrypt_unknown_key import decryptCaesarUnknownKey
from caesar_encrypt import encryptCaesar


# from caesar_decrypt_unknown_key import
def encryption_procedure():
    message = input("Enter a sentence to encrypt: ")
    key = input("Enter a numeric key value to encrypt with: ")

    encrypted_text = encryptCaesar(message, key)
    print(f"Encrypted result: {encrypted_text}")


def decryption_procedure():
    message = input("Enter a sentence to decrypt: ")
    key = input("Enter a numeric key value to decrypt with: ")

    decrypted_text = decryptCaesar(message, key)
    print(f"Decrypted result: {decrypted_text}")


def decryption_bruteforce_procedure():
    message = input("Enter a sentence to decrypt: ")
    key, decrypted_text = decryptCaesarUnknownKey(message)

    print(f"Decrypted result: {decrypted_text}")
    print(f"The Key of encryption: {key}")


def decryption_cryptanalysis_procedure():
    message = input("Enter a sentence to decrypt: ")
    key, decrypted_text = decryptCaesarCryptanalysis(message)

    print(f"Decrypted result: {decrypted_text}")
    print(f"The Key of encryption: {key}")


def chi_squared_procedure():
    message = input("Enter a sentence to decrypt: ")
    key, decrypted_text = decryptCaesarCHIsquared(message)

    print(f"Decrypted result: {decrypted_text}")
    print(f"The Key of encryption: {key}")


def main():
    procedures_by_input = {
        "encrypt": encryption_procedure,
        "decrypt": decryption_procedure,
        "bruteforce": decryption_bruteforce_procedure,
        "cryptanalysis": decryption_cryptanalysis_procedure,
        "chi": chi_squared_procedure,
    }
    procedures_by_input[sys.argv[1]]()


if __name__ == "__main__":
    main()
