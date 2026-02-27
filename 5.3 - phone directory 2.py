directory = {}

while True:
    query = int(input("command (1 search, 2 add, 3 quit): "))
    if query == 2:
        name = input("name: ")
        number = input("number: ")
        print("ok!")
        if name not in directory:
            directory[name] = []
        directory[name].append(number)
        print(directory)
        continue
    elif query == 1:
        name = input("name: ")
        if name in directory:
            for number in directory[name]:
                print(number)
        else:
            print("no number")
        continue
    elif query == 3:
        print("quitting...")
        break


