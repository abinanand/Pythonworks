"""
filter(function,iterable)

"""

lst=[10,2,11,12,1,16,15,19]


even_lst = list(filter(lambda n:n%2==0,lst))

print(even_lst)

odd_lst = list(filter(lambda n:n%2!=0,lst))

print(odd_lst)

num_greater_five = list(filter(lambda n:n>5,lst))
print(num_greater_five)