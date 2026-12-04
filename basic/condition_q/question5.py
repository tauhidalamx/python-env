order_size = input("Enter the order size: ")
extra_shot = True
if order_size == "small":
    extra_shot = False
elif order_size == "medium":
    extra_shot = True
elif order_size == "large":         
    extra_shot = True