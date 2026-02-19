#userange- giving the range for the table
userange=(int(input("enter userange:")))
userange1=(int(input("enter userange:")))

table=(int(input("enter a table:")))


for userinput in range(userange,userange1):
    print(userinput * table)
