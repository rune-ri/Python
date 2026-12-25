from map import alphabet_map


def decryptCaesar(string, key):
    # basically the same as encyption but isntead of adding, we subtract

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
            encrypted[index] = (alphabet_map[char] - key_number) % MOD_VALUE
        index = index + 1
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
