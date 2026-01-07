word = "a man a plan a canal panama"

dic_word = {}

for ch in word:

    if ch in dic_word:

        dic_word[ch]+=1

    else:

        dic_word[ch]=1

for k,v in dic_word.items():

    if v>1 and k.isalpha():

        print(k)

