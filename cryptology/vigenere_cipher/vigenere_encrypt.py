from map import alphabet_map


def encryptVigenere(key, string):
    """
    Encrypts a given string using the Vigenère cipher.

    The function preserves the original capitalization and spacing
    of the input string.

    Args:
        key: The encryption key.
        string: The plaintext string to encrypt.

    Returns:
        The encrypted string with its original formatting preserved.
    """

    # its like caesar but it would be simpler to do this:
    # 1. first note down places wher eits capital and where its space.
    # 2. remove the spaces and lower case it.
    # 3. then divide it into 3 sections using for loop with mod function.
    # 4. then for each of the lists. use the values in key.
    # 5. wait we also need to decide how many lists to make based on key length.
    #   so list of lists with size of inner list to be length of string divided by length of key ceiling function.
    # 6. then for each string, we will add a the key to the alphabet and then complete the encryption.
    # 7. then alphabets can have their spaces and capitals returned and then returned.

    # --------------------------------------------------
    # Step 1: Prepare the input and encryption key
    # --------------------------------------------------
    # Convert the plaintext and key into lists of characters.
    # Convert the key characters into their corresponding numerical values.
    string = toArray(string)
    key = toArray(key)
    key = toNumbers(key)

    # --------------------------------------------------
    # Step 2: Record the original formatting
    # --------------------------------------------------
    # Store the positions of spaces and capital letters so that
    # the original formatting can be restored after encryption.
    spaceArray = findSpaces(string)
    capitalArray = findCapitals(string)

    # --------------------------------------------------
    # Step 3: Clean and convert the plaintext
    # --------------------------------------------------
    # Remove spaces and convert all capital letters to lowercase.
    # Convert the resulting characters into numerical values.
    cleaned = removeSpaces(removeCapital(string))
    cleaned = toNumbers(cleaned)

    # --------------------------------------------------
    # Step 4: Determine the dimensions of the encryption grid
    # --------------------------------------------------
    # The number of columns corresponds to the length of the key.
    # The number of rows is calculated using ceiling division so
    # that the grid can accommodate the entire plaintext.
    cols = len(key)
    rows = (len(cleaned) + (cols - 1)) // cols

    # --------------------------------------------------
    # Step 5: Initialize the encryption grid
    # --------------------------------------------------
    # Create a two-dimensional list with the calculated number
    # of rows and columns. Initialize every position with None.
    grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(None)
        grid.append(row)

    # --------------------------------------------------
    # Step 6: Populate the grid with the plaintext values
    # --------------------------------------------------
    # Distribute the plaintext values across the grid row by row.
    # Use a counter to keep track of the current plaintext position.
    counter = 0
    for i in range(rows):
        for j in range(cols):
            if counter < len(cleaned):
                grid[i][j] = cleaned[counter]
                counter += 1

    # --------------------------------------------------
    # Step 7: Apply the Vigenère encryption
    # --------------------------------------------------
    # Add the corresponding key value to each plaintext value.
    # The column index determines which key value is used.
    # Modulo 26 ensures that the resulting value remains within
    # the range of the alphabet.
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != None:
                grid[i][j] = (grid[i][j] + key[j]) % 26

    # --------------------------------------------------
    # Step 8: Reconstruct the encrypted numerical sequence
    # --------------------------------------------------
    # Flatten the two-dimensional grid into a single list.
    # Ignore positions that were not populated with plaintext values.
    string2 = []
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != None:
                string2.append(grid[i][j])

    # --------------------------------------------------
    # Step 9: Convert the encrypted values back into characters
    # --------------------------------------------------
    string2 = toAlphabets2(string2)

    # --------------------------------------------------
    # Step 10: Restore the original formatting
    # --------------------------------------------------
    # Reinsert spaces and restore the original capital letters.
    string2 = insertCapitals(string2, capitalArray)
    string2 = insertSpace(string2, spaceArray)
    string2 = toString(string2)

    # --------------------------------------------------
    # Step 11: Return the encrypted string
    # --------------------------------------------------
    return string2


# --------------------------------------------------
# Character and numerical conversion functions
# --------------------------------------------------


def toNumbers(array):
    """
    Converts a list of alphabetic characters into their corresponding
    numerical values using alphabet_map.

    Args:
        array: A list of characters.

    Returns:
        A list containing the numerical values of the characters.
    """
    array2 = []
    for i in array:
        array2.append(alphabet_map[i])
    return array2


def toAlphabets(array):
    """
    Converts a list of numerical values back into alphabetic characters
    by searching through alphabet_map.

    Args:
        array: A list of numerical values.

    Returns:
        A list containing the corresponding alphabetic characters.
    """
    array2 = []
    for i in array:
        for key, value in alphabet_map.items():
            if i == value:
                array2.append(key)
    return array2


def toAlphabets2(array):
    """
    Converts a list of numerical values back into alphabetic characters
    using a reversed version of alphabet_map.

    Args:
        array: A list of numerical values.

    Returns:
        A list containing the corresponding alphabetic characters.
    """
    # create reverse mapping
    reverse_map = {v: k for k, v in alphabet_map.items()}
    array2 = []
    for i in array:
        array2.append(reverse_map[i])
    return array2


# --------------------------------------------------
# String and list conversion functions
# --------------------------------------------------


def toArray(string):
    """
    Converts a string into a list of individual characters.

    Args:
        string: The input string.

    Returns:
        A list containing each character of the string.
    """
    array = []
    for i in string:
        array.append(i)
    return array


def toString(array):
    """
    Combines a list of characters into a single string.

    Args:
        array: A list of characters.

    Returns:
        A string containing all elements of the list.
    """
    string = ""
    for i in array:
        string = string + i
    return string


# --------------------------------------------------
# Formatting detection and removal functions
# --------------------------------------------------


def findSpaces(array):
    """
    Identifies the positions of spaces in a character list.

    Args:
        array: A list of characters.

    Returns:
        A list containing the original indices of all spaces.
    """
    array2 = []
    counter = 0
    for i in array:
        if i == " ":
            array2.append(counter)
        counter += 1
    return array2


def removeSpaces(string):
    """
    Removes all spaces from a character list.

    Args:
        string: A list of characters.

    Returns:
        A new list containing only the non-space characters.
    """
    # its called a string but is actually an array.
    # i was thinking maybe calling the the oder of find space, find capital.
    # then remove them using this method that doesnt care about those indexes
    # then adding them back using the list of indexes that i have
    return [x for x in string if x != " "]


def removeCapital(string):
    """
    Converts all uppercase characters in a list to lowercase.

    Args:
        string: A list of characters.

    Returns:
        The modified list with all uppercase characters converted
        to lowercase.
    """
    # its called a string but it is actually an array
    counter = 0
    for i in string:
        if i.isupper():
            string[counter] = i.lower()
        counter += 1
    return string


def findCapitals(array):
    """
    Identifies the positions of uppercase characters in a list.

    Spaces are excluded from the position count so that the resulting
    indices correspond to the character positions after spaces
    have been removed.

    Args:
        array: A list of characters.

    Returns:
        A list containing the positions of uppercase characters.
    """
    array2 = []
    counter = 0
    for i in array:
        if i != " ":
            if i.isupper():
                array2.append(counter)
            counter += 1
    return array2


# --------------------------------------------------
# Formatting restoration functions
# --------------------------------------------------


def insertSpace(string, array):
    """
    Reinserts spaces into a character list at their original positions.

    Spaces are inserted in reverse order to prevent earlier insertions
    from shifting the positions of subsequent insertions.

    Args:
        string: The character list into which spaces are inserted.
        array: A list containing the original space positions.

    Returns:
        The modified character list with spaces restored.
    """
    for i in reversed(array):
        string.insert(i, " ")
    return string


def insertCapitals(string, array):
    """
    Restores uppercase characters at their original positions.

    Args:
        string: A character list containing the encrypted text.
        array: A list containing the original uppercase positions.

    Returns:
        A new character list with the appropriate characters
        converted back to uppercase.
    """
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
