# Take an input of number from the user and try to print it's table

n = int(input("Enter a number: "))


for i in range(1, 11):
    print(f"{n}  ╳  {i} = {n * i}")


