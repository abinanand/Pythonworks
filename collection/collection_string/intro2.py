text="123"

print(text.isdigit())           #return true if string object is a digit else return false

print("======================")

text="hello"                    

print(text.isalpha())           #return true if string object is an alphabet else return false

print("======================")

text="hello123"                 

print(text.isalnum())           #return true if string object is an alphabet and number else return false


print("======================")

text="Python programming is simple"

print(text.index("pro"))        #return index position of first occurance of substr but if not found returns error

print("======================")

text="Python programming is simple"

print(text.find("on"))          #return index position of first occurance of substr but if not found returns -1

print("======================")

text="Python programming is simple"

print(text.rfind("ing"))        #return index position of last occurance of substr but if not found returns -1

print("======================")

text="#food#"
print(text.strip("#"))          #used to remove from both end

print("======================")

text="#food#"
print(text.lstrip("#"))         #used to remove from left side only

print("======================")

text="#food#"
print(text.rstrip("#"))         #used to remove from right side only

print("======================")

text="Python programming is simple"

words=text.split(" ")           #used to split words, but mention the separator

print(words)