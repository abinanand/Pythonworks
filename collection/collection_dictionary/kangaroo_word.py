source_word = "technician"
target_word = "thin"

sp = 0
tp = 0
output = 0

while sp<len(source_word) and tp<len(target_word):

    if source_word[sp]==target_word[tp]:

        sp+=1
        tp+=1
        output+=1

    else:

        sp+=1

print(output==len(target_word))





        

