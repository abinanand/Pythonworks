word = ["radar","mom","mom","dad","level","madm","dam","madam","malayalam","malayalam","madam"]

dic_word = {}


for w in word:

    if w == w[::-1]:

        if w in dic_word:

            dic_word[w]+=1
        else:
            dic_word[w]=1

for k,v in dic_word.items():

    if v>1:

        print(k)





