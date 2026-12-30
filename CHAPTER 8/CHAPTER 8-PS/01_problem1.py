# Write a program using functions to find greatest of three numbers.

def greatestNum(num1, num2, num3):
    if(num1>num2 and num1>num3):
        print(f"Greatest number is num1: {num1}")
    elif(num2>num1 and num2>num3):
        print(f"Greatest number is num2: {num2}")
    else:
        print(f"Greatest number is num3: {num3}")


greatestNum(7, 3, 10)