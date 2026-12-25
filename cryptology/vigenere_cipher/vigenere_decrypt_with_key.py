from map import alphabet_map


def decryptVigenere(key, string):
    string = toArray(string)
    key = toArray(key)
    key = toNumbers(key)

    spaceArray = findSpaces(string)
    capitalArray = findCapitals(string)

    cleaned = removeSpaces(removeCapital(string))
    cleaned = toNumbers(cleaned)
    counter = 0
    for counter in range(len(cleaned)):
        cleaned[counter] = (cleaned[counter] - key[counter % len(key)]) % 26
        counter += 1

    cleaned = toAlphabets2(cleaned)

    cleaned = insertCapitals(cleaned, capitalArray)
    cleaned = insertSpace(cleaned, spaceArray)
    cleaned = toString(cleaned)

    return cleaned


def toNumbers(array):
    array2 = []
    for i in array:
        array2.append(alphabet_map[i])
    return array2


def toAlphabets(array):
    array2 = []
    for i in array:
        for key, value in alphabet_map.items():
            if i == value:
                array2.append(key)
    return array2


def toAlphabets2(array):
    reverse_map = {v: k for k, v in alphabet_map.items()}
    array2 = []
    for i in array:
        array2.append(reverse_map[i])
    return array2


def toArray(string):
    array = []
    for i in string:
        array.append(i)
    return array


def toString(array):
    string = ""
    for i in array:
        string = string + i
    return string


def findSpaces(array):
    array2 = []
    counter = 0
    for i in array:
        if i == " ":
            array2.append(counter)
        counter += 1
    return array2


def removeSpaces(string):
    return [x for x in string if x != " "]


def removeCapital(string):
    counter = 0
    for i in string:
        if i.isupper():
            string[counter] = i.lower()
        counter += 1
    return string


def findCapitals(array):
    array2 = []
    counter = 0
    for i in array:
        if i != " ":
            if i.isupper():
                array2.append(counter)
            counter += 1
    return array2


def insertSpace(string, array):
    for i in reversed(array):
        string.insert(i, " ")
    return string


def insertCapitals(string, array):
    array2 = []
    counter = 0
    for i in string:
        if i != " ":
            if counter in array:
                array2.append(i.upper())
            else:
                array2.append(i)
        counter += 1
    return array2
