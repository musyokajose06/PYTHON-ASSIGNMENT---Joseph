list_of_lists = [[1, 3], [5, 7], [9, 11], [13, 15, 17]]
count = 0  
for item in list_of_lists:
    if isinstance(item, list):
        count += 1  
print("Number of lists in said list of lists:", count)  