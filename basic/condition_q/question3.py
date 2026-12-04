inputmarks = int(input("Enter your marks: "))
if inputmarks >= 90 and inputmarks <= 100:
    print("A")
elif inputmarks >= 80 and inputmarks < 90:
    print("B")
elif inputmarks >= 70 and inputmarks < 80:
    print("C")
elif inputmarks >= 60 and inputmarks < 70:
    print("D")      
else:
    print("F")  