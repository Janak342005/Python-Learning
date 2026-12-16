# Let user enter the details and check whther the ticket is valid or not.   
# First we take the information of visitor like how many  elder childer young and adult are there
# Then we check which tickets the user has bought if the tickets are valid then we let them enter or suggest the next steps

import random

week = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday','saturday', 'sunday']

day_of_the_week = random.choice(week)

print(day_of_the_week)

weekdays = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday']
weekends = ['saturday', 'sunday']

print("Welcome to the JIsland theme park can i get few detials and your tickets please:")

tickets_child = int(input("How many childer under the age of 5 are with you: "))
tickets_young = int(input("How many young adults are there between the age of 5 - 18 : "))
tickets_adult = int(input("How many adults above the age of 19 to 49 : "))
tickets_elderly = int(input("How many elderly above the age of 50 are there : "))




available_tickets = {"young": 50, 'child': 0, 'elder': 40 , 'adult': 60}

total_people = tickets_adult + tickets_elderly + tickets_young + tickets_child

sum_of_tickets = (tickets_child * available_tickets['child']) + (tickets_adult * available_tickets['adult']) + (tickets_elderly * available_tickets['elder']) + (tickets_young * available_tickets['young'])


if day_of_the_week in weekdays:
    
    print(f'You have to pay {sum_of_tickets}')

elif day_of_the_week in weekends:
    print(f'You have to pay {sum_of_tickets + ((total_people - tickets_child) * 50)}')

print(f"youre being accompined by {tickets_child}-childerns, {tickets_young}- youngsters, {tickets_elderly}-elders, {tickets_adult} - adults.")
print(f'Youre {total_people} people in total')
print("Hope you enjoy your time here")






