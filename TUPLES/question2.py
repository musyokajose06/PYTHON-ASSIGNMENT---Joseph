original_list = [(), (), ('',), ('a', 'b'), ('a', 'b', 'c'), ('d')]
filtered_list = [t for t in original_list if t]
print(filtered_list)