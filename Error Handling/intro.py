"""
ERROR HANDLING
1.syntax error
2.logical error 
3.runtime error (exeception) 

BLOCK
try:
except:
finally:

KEY WORD
raise
assert

"""

num1 = int(input("Enter number 1 "))
num2 = int(input("Enter number 2 "))

try:
    result = num1 / num2

    print(result)

except Exception as e:

    print(e)

