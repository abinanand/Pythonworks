file_path = "Error Handling\\numbers.txt"
try:
    fr = open(file_path,"r")

    lst = []


    for line in fr:

        num = line.rstrip("\n")

        try:
            num = int(line)
            lst.append(num)


        except Exception as e:
            continue

    print(lst)
    print("MAX = ",max(lst))
    print("MIN = ",min(lst))
    print("TOTAL = ", sum(lst))

    number_count = {n:lst.count(n) for n in lst}
    print(number_count)

    max_value = max(number_count.values())
    freq = [k for k,v in number_count.items() if v==max_value]
    print(freq)

except Exception as e:

    print(e)





    

    


