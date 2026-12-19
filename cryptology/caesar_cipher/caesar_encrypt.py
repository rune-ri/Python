from map import alphabet_map

def encryptCaesar(string, key):

    # Create a list 
    # first we need to take the string,
    # then we divide the string into a list throuh for loop. something like 
    #   for each character in the string, add it to a list. so we create a list first.
    # then use map to turn each alphabet into a number. 
    #   in this also add the condition that all alphabets are turned to lowercase while 
    #   also adding to another list the positions where the letters were capslock.
    # then turn key to number.
    # then add that number to all values in the list, use for loop.
    # then for that loop use map again and then retranslate back to alphabet.
    # then from that list, turn that list back to string to return and print.

    MOD_VALUE = 26

    encrypted = []
    capitals = []
    index = 0
    for char in string:
        if char.isupper():
            capitals.append(index)
        encrypted.append(char.lower())
        index = index + 1
    key_number = alphabet_map[key.lower()]
    index = 0
    for char in encrypted:
        if char != " ":
            encrypted[index] = (alphabet_map[char] + key_number) % MOD_VALUE
        index = index + 1
    # i have not yet done the is capital check.
    # the method is isupper()
    result = ""
    index = 0
    for char in encrypted:
        if char != " ":
            for left, right in alphabet_map.items():
                if right == char:
                    if index in capitals:
                        result = result + left.upper()
                    else:
                        result = result + left
        else:
            result = result + char
        index = index + 1
    return result
