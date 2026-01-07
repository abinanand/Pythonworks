A = {1,2,3,4,5}
B = {4,5,6,7,8}

Common = A.intersection(B)
A_not_in_B = A.difference(B)
symm_diff = A.symmetric_difference(B)

print(Common)
print(A_not_in_B)
print(symm_diff)