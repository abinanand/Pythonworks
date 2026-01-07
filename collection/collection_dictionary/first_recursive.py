word ="ABBAACCAB"

dic_word = {}

for ch in word:

    if ch in dic_word:

        print(ch,"is the first recursive ")

        break
    else:

        dic_word [ch] = 1 