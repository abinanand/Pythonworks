odd_numbers = []
even_numbers = []
numbers = [1,34,45,43,24,26,27]

for i in numbers:

    if i%2==0:
        even_numbers.append(i)

    else:

        odd_numbers.append(i)

print("Odd_numbers = ",odd_numbers)
print("Even_numbers = ",even_numbers)
