def vowel_count(word):

    v_count=0
    VOWELS="aeiou"
    for ch in word.casefold():

        if ch in VOWELS:

            v_count+=1
    return v_count
print(vowel_count("ABIN"))
print(vowel_count("Hello Good Morning"))