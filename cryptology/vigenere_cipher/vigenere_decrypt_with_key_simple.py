from ..caesar_cipher.caesar_decrypt_known_key import decryptCaesar


def decryptVigenere(key, string):
    working = [""] * len(key)
    for counter in range(len(string)):
        working[counter % len(key)] += string[counter]
    for i in range(len(working)):
        working[i] = decryptCaesar(working[i], key)
    sentence = ""
    x = len(key)
    for i in range(len(string)):
        sentence += working[i % len(key)][i // len(key)]
    return sentence


# still need to fix the import
