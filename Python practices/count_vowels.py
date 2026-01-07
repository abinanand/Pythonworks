Word = "Microsoft Corporation. All rights reserved."

VOWELS = "aeiouAEIOU"

count = 0

for ch in Word:

        if ch in VOWELS:
                
                count+=1

print("Vowel count = ",count)
