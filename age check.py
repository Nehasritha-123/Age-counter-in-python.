valid = False

while not valid:
    try:
        age = int(input("Enter your age: "))
    
        if age % 2 == 0:
            print(f"{age} is an even number.")
        else:
            print(f"{age} is an odd number.")
            
        valid = True
        print("Success! Program closing.")

    except ValueError:
        print("Invalid input. Please enter a numerical value for age.")