def insert_space_before_capital(word):
    result = ''
    for char in word:
        if char.isupper():
            result += ' ' + char
        else:
            result += char
    return result.strip()

print(insert_space_before_capital("helloWorld"))