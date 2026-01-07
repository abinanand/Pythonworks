cart1 = {"Milk", "Bread", "Eggs", "Butter"}
cart2 = {"Bread", "Juice", "Eggs", "Cheese"}

both = cart1.intersection(cart2)
print("Both bought:", both)

only_cart1 = cart1.difference(cart2)
print(only_cart1)

only_cart2 = cart2.difference(cart1)
print(only_cart2)

atleast_one = cart1.union(cart2)
print(atleast_one)