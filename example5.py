a=[]
sum=1
for i in range(5):
      num=(int(input("value :")))
      a.append(num)
      print(a)
for i in a:
    sum=sum*i
    print("sum =",sum)
print("total =", sum)