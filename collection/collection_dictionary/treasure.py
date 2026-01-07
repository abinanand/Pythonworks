treasure = {"box1":"gold","box2":"silver","box3":"diamond","box4":"platinum"}

print(treasure["box3"])

#add a key value box5 iron

treasure["box5"]="iron"

print(treasure)

#check box6 exist if not add box6 copper

if "box6" not in treasure:

    treasure["box6"]="copper"

print(treasure)

#iterating dictionary

for k in treasure:

    print(k,treasure[k])    

#to print all keys

for k in treasure.keys():

    print("keys = ",k)

for v in treasure.values():

    print("values = ",v)

for k,v in treasure.items():

    print(k,v)

#def get(key,default value)

print(treasure.get("box10","empty box"))

print("task1")
print("task2")

#def pop()

treasure.pop("box2")
print(treasure)