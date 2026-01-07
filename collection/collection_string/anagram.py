def is_anagram(word1,word2):

    srt_word1 =sorted(word1.casefold())
    srt_word2 =sorted(word2.casefold())

    return srt_word1==srt_word2

print(is_anagram("listen","Silent"))
print(is_anagram("hai","hoi"))
    

