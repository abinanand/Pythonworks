word ="helloworld"
dic_text={}

for ch in word:
    if ch in dic_text:
        dic_text[ch]+=1

    else:
        dic_text[ch]=1

print(dic_text)