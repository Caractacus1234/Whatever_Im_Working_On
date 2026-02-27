def read_fruits(file):
    with open(file) as new_file:
        fruit_dict = {}
        for line in new_file:
            line = line.replace("\n", "")
            parts = line.split(";")
            fruit_dict[parts[0]] = parts[1]
    
    return fruit_dict
            







print(read_fruits("fruits.csv"))