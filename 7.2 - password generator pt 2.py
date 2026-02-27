def generate_strong_password(int, bool1, bool2):
    import random
    import string
    my_password = ""
    index = 0
    while index <= int:
        if bool1 == True and bool2 == False:
            pool = string.ascii_lowercase + string.digits
        elif bool1 == True and bool2 == True:
            pool = string.ascii_lowercase + string.digits + string.punctuation
        elif bool1 == False and bool2 == True:
            pool = string.ascii_lowercase + string.digits
        else: 
            pool = string.ascii_lowercase
        random_letter = random.choice(pool)
        my_password += random_letter
        index += 1
    return my_password



for i in range(10):
    print(generate_strong_password(8, True, True))