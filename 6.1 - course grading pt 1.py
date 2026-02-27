names = {}

name_file = input("Student information:")
exercises_file = input("Exercises completed:")

with open(name_file) as new_file:
    for line in new_file:
        parts = line.split(';')
        if parts[0] == "id":
            continue
        names[parts[0]] = (f"{parts[1]} {parts[2]}")

exercises = {}
with open(exercises_file) as new_file:
    for line in new_file:
        parts = line.strip().split(';')
        
        if parts[0] == "id":
            continue
        sum = 0
        numberline = parts[1:]
        
        for item in numberline:
            line.strip().split(";")
            if len(item) > 2:
                continue
            if item == ";":
                continue
            if item == "\n":
                continue
            sum += int(item)
           
        exercises[parts[0]] = sum

for id, name in names.items():
    if id in exercises:
        total = exercises[id]
        print(f"{name} {total}")


