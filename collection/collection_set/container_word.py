def is_container(word1,word2):

    st_word1 = set(word1)
    st_word2 = set(word2)

    return st_word1.issuperset(st_word2)

print(is_container("racecar","car"))
print(is_container("racecar","hace"))