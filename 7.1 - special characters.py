def separate_characters(my_string: str):
    from string import ascii_letters, punctuation 
    parts0 = ""
    parts1 = ""
    parts2 = ""
    
    for letter in my_string:
        if letter in ascii_letters:
            parts0 += letter
        elif letter in punctuation:
            parts1 += letter
        else:
            parts2 += letter
    parts = [parts0, parts1, parts2]
    return parts





parts = separate_characters("Olé!!! Hey, are ümläüts wörking?")
print(parts[0])
print(parts[1])
print(parts[2])