# Attempt problem 2 using while loop

l = ["Harry", "Soham", "Sachin", "Rahul"]

i=0
while(i<len(l)):
    if(l[i].startswith("S")):
        print(f"Hello {l[i]}")
    i+=1    



# Attempt problem 1 using while loop
n=int(input("Enter a number: "))

i=1
while(i<11):
     print(f"{n}  ╳  {i} = {n * i}")
     i+=1