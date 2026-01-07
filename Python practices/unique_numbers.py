numbers = [1,2,3,1,2,3,7,4,5,6,7]

unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)
print(sorted(unique))