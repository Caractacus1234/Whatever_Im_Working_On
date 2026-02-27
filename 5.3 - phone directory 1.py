directory = {}

while True:
    query = int(input("command (1 search, 2 add, 3 quit): "))
    if query == 2:
        name = input("name: ")
        number = input("number: ")
        print("ok!")
        directory[name] = number
        continue
    elif query == 1:
        name = input("name: ")
        if name in directory:
            print(directory[name])
        else:
            print("no number")
        continue
    elif query == 3:
        print("quitting...")
        break


