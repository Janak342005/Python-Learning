# Calculate the final bill with tip and divide it among the group

bill = float(input("Enter the bill : "))
tip = float(input("Enter the tip : "))
split = int(input("Enter the people to split between : "))

total = bill + (bill * (tip/100))

if split == 0:
    print(f"No one to split so the full share is yours : {total}")

else:
    print(f'{total/split:.2f}')



