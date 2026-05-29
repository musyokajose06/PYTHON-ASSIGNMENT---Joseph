original_dictionary = {'Cierra Vega': 175, 'Alden Cantrell': 180, 'Kierra Gentry': 165, 'Pierre Cox': 190}
filtered_dictionary = {key: value for key, value in original_dictionary.items() if value > 170}
print(filtered_dictionary)