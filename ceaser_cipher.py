# A Ceaser Cipher 

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

shift = int(input("Enter the shift : "))


def decipher_ceaser(alphabet, word,shift):

    deciphered  = ''


    for letter in word:

        is_upper = False

        if letter.isupper():
             is_upper = True


        if letter in alphabet:
          decipherer = alphabet.index(letter)
          deciphered += alphabet[(decipherer - shift) % len(alphabet)]
        elif is_upper:
          decipherer = alphabet.index(letter.lower())
          deciphered += alphabet[(decipherer - shift) % len(alphabet)].upper()
        else:
            deciphered += letter
        
        
    return deciphered



def cipher_ceaser(alphabet, word,shift):

    ciphered = ''

    for letter in word:
            is_upper = False

            if letter.isupper():
                is_upper = True


            if letter in alphabet:
                 cipherer = alphabet.index(letter)
                 ciphered += alphabet[(cipherer + shift) % len(alphabet)]
            elif is_upper == True:
                 cipherer = alphabet.index(letter.lower())
                 ciphered += alphabet[(cipherer + shift) % len(alphabet)].upper()

            else:
                 ciphered += letter



        
    return ciphered


ciphered_word  = cipher_ceaser(alphabet,"Ajanak",shift)
deciphered_word = decipher_ceaser(alphabet, ciphered_word,shift)

print(ciphered_word, deciphered_word)



