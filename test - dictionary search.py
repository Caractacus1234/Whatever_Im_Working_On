def find_keys_by_substring_in_value_loop(dictionary, substring):
    """
    Finds keys where the dictionary value contains a specific substring.
    """
    found_keys = []
    for key, value in dictionary.items():
        if substring in value:
            found_keys.append(key)
    return found_keys

# Example Usage:
my_dict = {
    'fruit1': 'apple pie',
    'fruit2': 'banana shake',
    'fruit3': 'apple juice'
}
search_string = 'apple'

result_keys = find_keys_by_substring_in_value_loop(my_dict, search_string)
print(result_keys)