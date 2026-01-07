def palindrome_words(words):

    p_words = []

    for w in words:

        if w==w[::-1]:

            p_words.append(w)
    return p_words
words = ["madam","malayalam","cat","racecar","act"]

print(palindrome_words(words))