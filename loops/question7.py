while True:
    numbers = int(input("Enter a number: "))
    if 1 <= numbers <= 10:
        print("Valid input")
        break
else:       
    print("Invalid input. Please enter a number between 1 and 10.")     