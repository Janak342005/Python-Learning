# Receive minutes from the user and then converte them to hours and show hours and minutes



userMinutes = int(input("Enter minutes : - "))

print(userMinutes)

hours = userMinutes // 60

minutes = (userMinutes - (hours * 60))

print(f"it is {hours} hours and {minutes} minutes")

