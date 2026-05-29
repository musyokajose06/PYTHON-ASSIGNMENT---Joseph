def first_three_characters(string):
    if len(string) <= 3:
        return string
    else:
        return string[:3]
    
print(first_three_characters("Hello, World!"))