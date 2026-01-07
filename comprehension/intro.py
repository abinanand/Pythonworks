"""
Comprehension = easy way to create a set|list|tuple|dictionary from a sequence

syntax = [return iteration condition] => List comprehension

"""

arr = [2,3,4,5,6,7]

add_five = [num+5 for num in arr]
print(add_five)

even_numbers = [num for num in arr if num%2==0]
print(even_numbers)

odd_numbers = [num for num in arr if num%2!=0]
print(odd_numbers)

square = [num**2 for num in arr]
print(square)