# Write a python function to print first n lines of the following patterns:
# ***
# **
# *


def pattern(n):
    for i in range(0, n):
     print("*"*(n-i), end="")
     print("")


pattern(3)


# using recursion

def patterns(n):
   if(n==0):
      return
   print("*" * n)
   pattern(n-1)

patterns(7)