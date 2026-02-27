alphabet = {1: "A", 2: "B", 3: "C", 4: "D", 5: "E"}

def alpha_box(layers: int):
    letter = alphabet[layers]
    width = ((layers * 2) - 1)
    height = width
    #row 1
    index = 1
    while index <= width:
        print(letter, end="")
        index+= 1
    



box = alpha_box(5)



