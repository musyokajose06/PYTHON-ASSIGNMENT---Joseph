def ceasar_cipher(string, shift):
    result = []
    for char in string:
        if char.isalpha():
            shift_amount = shift % 26
            if char.islower():
                shifted_char = chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
            else:
                shifted_char = chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
            result.append(shifted_char)
        else:
            result.append(char)
    return ''.join(result)

print(ceasar_cipher("Hello, World!", 5))    