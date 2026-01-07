def is_pangaram(word):

    word = word.casefold()

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    for ch in alphabet:

        if ch not in word:

            return False
        
    return True


print(is_pangaram("the qucik brown fox jumps over lazy dog"))

print(is_pangaram("My name is Abin"))