def longest(strings: list):
    longest = 0
    for item in strings:
        if len(item) > longest:
            longest_item = item
            longest = len(item)
    
    return longest_item





if __name__ == "__main__":
    strings = ["hi", "hiya", "hello", "howdydoody", "hi there"]
    print(longest(strings))
