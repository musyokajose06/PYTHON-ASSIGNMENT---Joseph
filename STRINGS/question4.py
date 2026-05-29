def delete_characters(string, characters_to_delete):
    result = ''.join(char for char in string if char not in characters_to_delete)
    return result

print(delete_characters("Hello, World!", "l"))