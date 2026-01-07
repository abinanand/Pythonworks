"""
defined as st={10,20} or set()
#unordered
#no-duplicates
#mutable

"""

bharath_foods ={"tea","coffe","battora","fruit meals","gheeroast","masala"}

pathans_foods ={"tea","coffee","boost","fried rice"}

all_foods = bharath_foods.union(pathans_foods)

common_foods = bharath_foods.intersection(pathans_foods)

bharath_unique_food = bharath_foods.difference(pathans_foods)

pathans_unique_food = pathans_foods.difference(bharath_foods)

print(all_foods)
print(common_foods)
print(bharath_unique_food)
print(pathans_unique_food)

print("================================")

set_a = {100,200,300,10}
set_b = {100,300}

print(set_a.issuperset(set_b))
print(set_b.issubset(set_a))

symm_diff = set_a.symmetric_difference(set_b)

print(symm_diff)

set_a.add(5)

print(set_a)