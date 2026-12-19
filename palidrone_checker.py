# Check if the given  word is a palidrome or not 

# So the approach im thinking of is simple we take our word then we reverse it and compare it with our original one


def palidrome_checker(word):

    return word.lower() == word[:: -1].lower()


print(palidrome_checker("RaceCar"))


