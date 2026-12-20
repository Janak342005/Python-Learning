
try:
    with open("janak.txt", "r") as f:
            
        file_to_read = f.read()

        line_split = file_to_read.splitlines()

        number_of_lines = len(line_split)

        print(number_of_lines)

except FileNotFoundError:
        print("File not found")    


    

