from map import alphabet_map
from english_words import get_english_words_set
from caesar_decrypt_known_key import decryptCaesar

# i am new to english dictionary library so i am learning for now

ENGLISH_DICT = get_english_words_set(['web2'], lower=True)
# get all the english words as a set 
# web2 is the version we want to use.
# lower true ensures that all are lower case
# i think i remember that set has quick lookup so this is good.

def decryptCaesarUnknownKey(string):
    candidate = ""
    alphabet_version = ""
    for key in range(0,26):
        for left, right in alphabet_map.items():
            if right == key:
                candidate = decryptCaesar(string, left)
                alphabet_version = left
        # now we check for each word in the candidate string, 
        #   if that candidate is in ENGLISH_DICT
        words = candidate.lower().split()
        # split most likely splits a sentence into list of words
        real_word_counter = 0
        length = len(words)
        for word in words:
            if word in ENGLISH_DICT:
                real_word_counter += 1
        if real_word_counter >= 0.5 * length:
            return alphabet_version, candidate
    return None, None




