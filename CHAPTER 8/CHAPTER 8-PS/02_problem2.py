# Write a python program using function to convert celsius to Fahrenheit.

def convertTemperature(c):
    f=(c*9/5)+32
    print(int(f))

convertTemperature(40)

def f_to_c(f):
    return 5*(f-32)/9


f = int(input("Enter temperature in F: "))
c = f_to_c(f)
print(f"{round(c, 2)}C")