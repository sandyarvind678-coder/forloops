input1=int(input("enter number"))
input2=int(input("enter number"))
data=0
data1=0   
for input in range(input1,input2):
    if input%2==0:
        print("Even number",input)
        data=data+1
        #print("total event count:",data)

    else :
        print("Odd number",input)
        data1=data1+1
        #print("total odd count:", data1)
print("total event count:",data)
print("total odd count:", data1)


