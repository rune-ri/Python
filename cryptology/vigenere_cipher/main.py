import sys

from vigenere_decrypt_with_key import decryptVigenere
from vigenere_encrypt import encryptVigenere


def encryption_procedure(key, string):
    encrypted_text = encryptVigenere(key, string)

    print("\n" + "=" * 50)
    print("              VIGENÈRE ENCRYPTION")
    print("=" * 50)

    print(f"\n  Key       : {key}")
    print(f"  Plaintext : {string}")
    print(f"  Encrypted : {encrypted_text}")

    print("\n" + "=" * 50 + "\n")


def decryption_procedure(key, string):
    decrypted_text = decryptVigenere(key, string)

    print("\n" + "=" * 50)
    print("              VIGENÈRE DECRYPTION")
    print("=" * 50)

    print(f"\n  Key         : {key}")
    print(f"  Cipher Text : {string}")
    print(f"  Decrypted   : {decrypted_text}")

    print("\n" + "=" * 50 + "\n")


def main():
    procedure_by_input = {
        "encrypt": encryption_procedure,
        "decrypt": decryption_procedure,
    }

    procedure_by_input[sys.argv[1]](*sys.argv[2:])


if __name__ == "__main__":
    main()
