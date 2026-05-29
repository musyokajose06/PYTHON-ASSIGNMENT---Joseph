characters = ['p', 'q']
n = 5
result = [item + str(i) for i in range(1, n + 1) for item in characters]
print(result)
