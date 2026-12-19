# Find the number of times a letter apperes in the sentence

sentence_to_test = 'kkkkkkklkkkkkkokkuKKKKKKLL'

letter_times = {}

for letter in sentence_to_test.lower():
    if letter in letter_times:
        letter_times[letter] += 1
    else:
        letter_times[letter] = 1

print(letter_times)