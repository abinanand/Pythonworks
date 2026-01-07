word = "Python programming is very interesting"

sentence = word.split(" ")

word_length = {ch for ch in sentence if len(ch)>5}

print(word_length)