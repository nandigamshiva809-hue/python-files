numbers = [1, 2, 2, 3, 4, 4, 5]
result = []

for i in numbers:
    found = False

    for j in result:
        if i == j:
            found = True
            break

    if not found:
        result.append(i)

print("List after removing duplicates:")
print(result)
