def histogram(string):
    histogram_dictionary = {}
    for letter in string:
        if letter not in histogram_dictionary:
            histogram_dictionary[letter] = 0
        histogram_dictionary[letter] += 1
    
    return histogram_dictionary
        

    
    


dictionary = histogram("edwinrichardskees")

for key, value in dictionary.items():
    print(key, end=" ")
    index = 1
    while index <= value:
        if index < value:
            print("*", end="")
            index += 1
            continue
        elif index == value:
            print("*")
            break

