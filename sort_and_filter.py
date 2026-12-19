# Take a list of number then make a different list with only unique values of earlier list



# A list of number with intentional duplicates
number_of_list = [0,1,2,3,4,5,5,3,0]


# A new list to store only unique values of the number of list
new_number_list = []


# The value last value of the list
num = 0

# A for loop looping over the number_of_list
for number in number_of_list:


   if number not in new_number_list:
      new_number_list.append(number)


print(new_number_list)

