# i just wanna try to decrypt this thing once cryptanalytically.
# method is simple just count the alphabet repetation
# use highest repetition to see if it is posible to decrypt to find keys.
# obviously that is not possible, technically i should check this with all values
#   map all of them such that for a particular shift, it minimizes the differnece,
#   then its well thought out.

# do note that this is extremely simplified method.
import math

from caesar_decrypt_known_key import decryptCaesar
from map import alphabet_map


def decryptCaesarCryptanalysis(string):
    alphabets = [0] * 26
    # for each alphabet in string, i basically find the reverse mapping location of it.
    # then increment by 1 in that index.
    for alphabet in string:
        if alphabet != " ":
            alphabets[alphabet_map[alphabet.lower()]] += 1
    letter = alphabets.index(max(alphabets))
    # letter e is hte most used in english so basically we check the difference betwen
    #   the index and `e`
    diff = (letter - 4) % 26

    newString = ""
    for left, right in alphabet_map.items():
        if right == diff:
            newString = decryptCaesar(string, left)
            break
    return left, newString


def decryptCaesarCHIsquared(string):
    ENGLISH_FREQS = {
        "a": 8.167,
        "b": 1.492,
        "c": 2.782,
        "d": 4.253,
        "e": 12.702,
        "f": 2.228,
        "g": 2.015,
        "h": 6.094,
        "i": 6.966,
        "j": 0.153,
        "k": 0.772,
        "l": 4.025,
        "m": 2.406,
        "n": 6.749,
        "o": 7.507,
        "p": 1.929,
        "q": 0.095,
        "r": 5.987,
        "s": 6.327,
        "t": 9.056,
        "u": 2.758,
        "v": 0.978,
        "w": 2.360,
        "x": 0.150,
        "y": 1.974,
        "z": 0.074,
    }
    # need to learn chi squared for now.
    # from what i undersntad its just to understand and calculate over distributions.
    # which is given above as percentable.

    # for this, it is still exhaustive, just we do not do the whole calculations, we
    #   get some values from encryptoin, and then use taht value only

    # so we need to keep track of the best shift
    best_shift = 0

    # since we are trying to minimize the difference in chi squared,
    #   we go from high values to lower, chang eto lower everytime
    #   a new value is found, else keep it and ignore larger values.
    lowest_score = 9999999.0

    best_decrypted_text = ""
    # this will hold the best decrpted text.

    # now we test all possible shifts.
    for shift in range(26):
        # first try to decrypt
        a = ""
        for left, right in alphabet_map.items():
            if right == shift:
                a = left
        candidate = decryptCaesar(string, a)

        letter_counts = {
            "a": 0,
            "b": 0,
            "c": 0,
            "d": 0,
            "e": 0,
            "f": 0,
            "g": 0,
            "h": 0,
            "i": 0,
            "j": 0,
            "k": 0,
            "l": 0,
            "m": 0,
            "n": 0,
            "o": 0,
            "p": 0,
            "q": 0,
            "r": 0,
            "s": 0,
            "t": 0,
            "u": 0,
            "v": 0,
            "w": 0,
            "x": 0,
            "y": 0,
            "z": 0,
        }
        # this was needed so that for each shift, we can count thefrequency
        #   and then use it to check if the decryption works.
        #   This method basically tries to ignore the use of dictinoary.
        total_letters = 0

        for char in candidate.lower():
            if char in letter_counts:
                letter_counts[char] += 1
                total_letters += 1

        current_score = 0

        for letter in ENGLISH_FREQS:
            # check how many times we expec tto see it in total using percentage.
            expected = (ENGLISH_FREQS[letter] / 100) * total_letters
            # so x percentage of total = expected.

            observed = letter_counts[letter]

            diff = observed - expected

            squared_diff = math.pow(diff, 2)

            # technically not reuqired but just in case check
            if expected > 0:
                current_score = current_score + (squared_diff / expected)

        # so we have found the value with the best score.
        # the only issue is taht it onbly increases the probability
        #   of result being ture, never guarantees truth.
        # on the good size now names that are not in dictionary can be decoded to
        #   a certain extent maybe.
        if current_score < lowest_score:
            lowest_score = current_score
            best_shift = shift
            best_decrypted_text = candidate
    x = ""
    for left, right in alphabet_map.items():
        if right == best_shift:
            x = left
    return x, best_decrypted_text
