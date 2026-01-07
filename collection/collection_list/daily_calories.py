calories = [1450,1500,1300,1700,1650,1500,2400]

calories[4] = 2300

print(calories)


print("==========================")

print("iteration using index")

for i in range (0,len(calories)):
    print(calories[i])

print("object==")

for cal in calories:

    print(cal)
print("==========================")

for cal in calories:

    if cal>1300:

        print(cal)

print("==========================")

for i in range (0,len(calories)):

    if calories[i]>1300:

        print(calories[i])

print("==========================")

total = 0

for cal in calories:

    total+=cal

print(total)

print("==========================")

avg = 0

for cal in calories:

    total+=cal
avg = total/len(calories)

print(avg)