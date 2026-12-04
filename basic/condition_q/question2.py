movieticket = int(input("Enter your age: "))
day = "Wendesday"
price = 12 if movieticket >= 18 else 8
if day == "Wendesday":
    price = price - 2
print(f"Your ticket price is: ${price}")