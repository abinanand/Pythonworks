text = "this is a python program for word count this program is simple"

result = text.split(" ")
output = {w:result.count(w) for w in result}

print(output)
