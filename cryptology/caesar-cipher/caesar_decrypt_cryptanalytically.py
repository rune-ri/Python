# i just wanna try to decrypt this thing once cryptanalytically. 
# method is simple just count the alphabet repetation 
# use highest repetition to see if it is posible to decrypt to find keys.
# obviously that is not possible, technically i should check this with all values 
#   map all of them such that for a particular shift, it minimizes the differnece, 
#   then its well thought out.

# do note that this is extremely simplified method.
from map import alphabet_map
from caesar_decrypt_known_key import decryptCaesar

def decryptCaesarCryptanalysis(string):
    alphabets = [0]*26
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
