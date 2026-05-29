original_list = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
modified_list = [t[:-1] + (100,) for t in original_list]
print(modified_list)