"""
def append(value)
def insert(index,value)

"""

orders = ["tea","coffe","dosa","idli","biriyani"]

orders.append("fried rice")                 #add objects to the end of the list

print(orders)

orders.insert(3,"chapathi")                 #add objects to the mentioned index position

print(orders)

orders.pop(3)                               #remove the index position object, by default = -1

print(orders)

orders.remove("tea")                        #remove the value from the list

print(orders)

position = orders.index("idli")             #return the first index f value
print(position)

Frequency = orders.count("coffe")           #return the number of ocuurance of value
print(Frequency)


orders.reverse()                            #return the reverse of the list

print(orders)

orders.sort(reverse=True)                   #return the sorted list, def sort(reverse=True) which means sorted in decending order

print(orders)

a_fav_colour = ["blue","black","white"]
b_fav_colour = a_fav_colour.copy()          #copy the list

print("a_fav_colour",a_fav_colour)
print("b_fav_colour",b_fav_colour)