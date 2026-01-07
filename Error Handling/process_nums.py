file_path = "Error Handling\\nums.txt"

try:
    fr = open(file_path,"r")

    lst =[]

    numbers = []


    for line in fr:

        num = line.rstrip("\n")

        num = lst.append(num)
    print(lst)

    for n in lst:
        try:
            num = int(n)
            numbers.append(num)
        except Exception as e:
            continue

    even_numbers = [num for num in numbers if num%2==0]
    print(even_numbers)

    count_even = {num:numbers.count(num) for num in even_numbers}

    print(count_even)
       

        




    


except Exception as e:

    print(e)

    

