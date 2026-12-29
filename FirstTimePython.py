
gettingtableOfThisNumber = int(input("Enter the number - "))
maxTableCanReach = gettingtableOfThisNumber * 10

#for out in range(gettingtableOfThisNumber, maxTableCanReach + 1, gettingtableOfThisNumber): 
   # print(out)

for output in range(1, 11): 
    print(gettingtableOfThisNumber * output)