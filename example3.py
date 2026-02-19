value=int(input("Enter a number: "))
value1=int(input("Enter a number: "))
value_range=int(input("Enter a range: "))
value_range1=int(input("Enter a range: "))
for input in range(value_range,value_range1):
    if value%input==0:
        print("Entered number is divisible by value:",value)
    if value1%input==0:
        print("Entered number is divisible by value1:",value1)

