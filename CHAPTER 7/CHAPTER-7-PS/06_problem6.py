# write a program to calculate the factorial of a given number using for loop

num=int(input("Enter a number: "))

i=1
result=1
while(i<=num):
    result*=i
    i+=1

print(result)