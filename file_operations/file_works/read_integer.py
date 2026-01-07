file_path = "file_operations\\file_works\\integer.txt"

fr = open(file_path,"r")
prime_number =[]

for line in fr:

    num = int(line.rstrip("\n"))

    for i in range(2,num):
        if num%i==0:
            break
    else:

        prime_number.append(num)
print(prime_number)

            