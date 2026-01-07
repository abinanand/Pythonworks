output = []
arr =[10,11,12,13,13,13,8,10,9]

for num in arr:

    count_arr = arr.count(num)

    if count_arr>1 and num not in output:

        output.append(num)

print(output)

