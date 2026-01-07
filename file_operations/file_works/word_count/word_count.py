story_path = "file_operations\\file_works\\word_count\\story.txt"

fr_story = open(story_path,'r')
word_count = {}

for line in fr_story:

    word = line.split(" ")

    for w in word:
        w = w.rstrip(",")
        w = w.rstrip(".")
        if w in word_count:
            word_count[w]+=1
        else:
            word_count[w]=1

    print(word_count)

    max_count = {k:v for k,v in word_count.items() if v==max(word_count.values())}
    print(max_count)