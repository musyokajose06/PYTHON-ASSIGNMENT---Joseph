# add the two lists separately and then find the difference between the two lists
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
difference = [list1[i] - list2[i] for i in range(len(list1))]
print(difference)