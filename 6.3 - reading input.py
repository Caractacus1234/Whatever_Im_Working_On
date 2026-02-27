def read_input(query, number1, number2):
    while True:
        try:
            input_str = input(query)
            number = int(input_str)
            if number1 < number < number2:
                return number
        except:
            ValueError
    
        print(f"You must type in an integer between {number1} and {number2}")
        continue






number = read_input("Please type in a number: ", 5, 10)
print("You typed in:", number)