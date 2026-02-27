def generate_password(int):
    import random
    import string
    my_password = ""
    index = 0
    while index <= int:
        random_letter = random.choice(string.ascii_lowercase)
        my_password += random_letter
        index += 1
    return my_password






for i in range(10):
    print(generate_password(8))