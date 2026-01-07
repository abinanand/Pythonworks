arr = [10,20,11,20,10,20,12,13]

output = {num:arr.count(num) for num in arr}
print(output)


text = "programming"

result = {w:text.count(w) for w in text}
print(result)