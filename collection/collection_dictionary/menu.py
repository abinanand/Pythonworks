menu = {"tea":12,
        "masala_dosa":70,
        "biriyani":170,
        "shawarma":140,
        "meals":60
        }

for k in menu.keys():

    print(k)

for k,v in menu.items():

    print(k,v)
print("====================")

#display menu under Rs 100

for k,v in menu.items():

    if v<100:

        print(k,v)

print("====================")

#fetch price of biriyani

item_price = menu.get("biriyani")

print(item_price)

print("====================")

#check item tea is exist, if exist update price to 10

if "tea" in menu:

    menu["tea"]-=2

    print(menu)
