def change_case(orig_string: str):
    import string
    newstr = ""
    for letter in orig_string:
        if letter in string.ascii_lowercase:
            upperletter = letter.upper()
            newstr += upperletter
        if letter in string.ascii_uppercase:
            lowerletter = letter.lower()
            newstr += lowerletter
    return newstr

def split_in_half(orig_string: str):
    midpoint = len(orig_string) // 2
    first_half = orig_string[:midpoint]
    second_half = orig_string[midpoint:]
    string_tuple = (first_half, second_half)
    return string_tuple

def remove_special_characters(orig_string: str):
    import string
    boring_word = ""
    for letter in orig_string:
        if letter in string.punctuation:
            continue
        else:
            boring_word += letter
    return boring_word


if __name__ == "__main__":
    test = remove_special_characters("WhEeE!")
    print(test)
    
