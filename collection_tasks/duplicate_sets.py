numbers = [1, 2, 3, 2, 4, 5, 1, 6]

output =[]


for num in numbers:

    if numbers.count(num)>1 and num not in output:

        output.append(num)

print(output)