lst = ["10","20","hello","300","hai","4 00"]

#sum , min, max, sort

numbers = []

for el in lst:
    try:
        num = int(el)
        numbers.append(num)
    except Exception as e:

        continue

print(numbers)

print("max_element= ",max(numbers))
print("min_element= ",min(numbers))
print("srt_numbers= ",sorted(numbers))
print("Total = ",sum(numbers))



