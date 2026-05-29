numbers = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
non_zero_numbers = [num for num in numbers if num != 0]
zero_numbers = [num for num in numbers if num == 0]
result = non_zero_numbers + zero_numbers
print("Original list:")
print(numbers)
print("Move all zero digits to end of the said list of numbers:")
print(result)
