"""
extracting a portion from an object

result = object[start:stop:step]

"""


company_name = "Luminar Technolab"
               #01234567890123456
sliced_word = company_name[8:17]

print(sliced_word)

print("========================")

alternative_word = company_name[::2]
print(alternative_word)
reverse_word = company_name[::-1]
print(reverse_word)


