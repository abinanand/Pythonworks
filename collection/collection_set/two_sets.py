set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}


common = set_a.intersection(set_b)

diff = set_a.difference(set_b)

symm_diff = set_a.symmetric_difference(set_b)

print(common)
print(diff)
print(symm_diff)