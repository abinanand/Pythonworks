def is_anagram(word1,word2):
    
    word1=word1.casefold()
    word2=word2.casefold()

    if len(word1)!=len(word2):

        return False

    for ch in word1:

        count_w1 = word1.count(ch)
        count_w2 = word2.count(ch)

        if count_w1!=count_w2:

            return False
    return True

print(is_anagram("cat","Act"))
print(is_anagram("hai","haig"))
