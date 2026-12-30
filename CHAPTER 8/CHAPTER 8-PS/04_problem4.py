# Write a recursive function to calculate the sum of first n natural numbers.


def sumNatural(n):
    if(n==0):
        return 0
    return n+sumNatural(n-1)


num=int(input("Enter a number: "))
sum=sumNatural(num)

print(sum)