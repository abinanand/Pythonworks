def vowel_count(word):

    v_count = 0
    VOWELS = "aeiou"

    for ch in word.casefold():

        if ch.isalpha():
            if ch in VOWELS:

                v_count+=1

    return v_count

def consonant_count(word):

    c_count = 0

    VOWELS = "aeiou" 
    
    for ch in word.casefold():

        if ch.isalpha():

            if ch not in VOWELS:

                c_count+=1
    return c_count

print("Vowel count is = ",vowel_count("My name is Abin"))
print("Consonant count is = ",consonant_count("My name is Abin"))















