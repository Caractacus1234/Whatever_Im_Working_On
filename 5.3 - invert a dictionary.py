def invert(dictionary: dict):
    inverse_dict = {}
    for key in dictionary:
        inverse_dict[dictionary[key]] = key
    dictionary = inverse_dict
    return dictionary



s = {1: "first", 2: "second", 3: "third", 4: "fourth"}
    
print(invert(s))

#pow