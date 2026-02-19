a=[]
value=int(input("enter input range"))
for i in range(value):
    num=(int(input("enter number: ")))
    a.append(num)
print(a)
for i in a:
    if i%2==0 and i%4==0:
        print("divisible by 2 and 4: given input=",i)
    else:
        print("not divisible by 2 and 4: given input=",i)