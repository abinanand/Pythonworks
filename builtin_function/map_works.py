"""
map(function,iterable)

"""
lst=[4,5,6,7]

square_lst = list(map(lambda n:n**2,lst))

cube_lst = list(map(lambda n:n**3,lst))

add_five = list(map(lambda n:n+5,lst))

print(square_lst)
print(cube_lst)
print(add_five)