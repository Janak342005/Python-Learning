# Find the largest number from a list without using the max() function of python

import random

numbers = []
largest_number = 0

for num in range(1,50):
  numbers.append(num)


numbers_for_test = random.sample(numbers, 17)




for number in numbers_for_test:
  
  if number > largest_number:
    largest_number = number



print(f'largest number is {largest_number}')
print(f'max num is {max(numbers_for_test)}')


