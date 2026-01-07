words = ["radar","level","dam","madam","act","cat","radar","level","madam","malayalam"]

palindrome_words_count = {w:words.count(w)  for w in words if w==w[::-1]}
print(palindrome_words_count)
