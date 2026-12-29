
factorialNumber = int(input("Enter the number - "))

#for out in range(gettingtableOfThisNumber, maxTableCanReach + 1, gettingtableOfThisNumber): 
   # print(out)

# for output in range(1, 11): 
#     print(gettingtableOfThisNumber * output)

#Factorial Program
factorial = 1
for num in range(1, factorialNumber+1):
    factorial *= num
    if factorialNumber == num:
        break
print(factorial)
