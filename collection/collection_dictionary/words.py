#output
#word_count = {"hai":2,"hello":2,"python":1}

words = ["hai","hello","hai","hello","python","hai"]
dic_words={}

for w in words:
    if w in dic_words:
        dic_words[w]+=1

    else:

        dic_words[w]=1

print(dic_words)
