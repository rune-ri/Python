# from caesar_decrypt_known_key import 
from caesar_encrypt import encryptCaesar
# from caesar_decrypt_unknown_key import
def main():
    message = input("Enter a sentence to encrypt: ")
    key = input("Enter a numeric key value to encrypt with: ")

    encrypted_text = encryptCaesar(message, key)
    print(f"Encrypted result: {encrypted_text}")

if __name__ == "__main__":
    main()

