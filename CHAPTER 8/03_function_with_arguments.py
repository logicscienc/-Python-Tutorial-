def goodDay(name):   # name is a parameter
    print(f"Good Day {name}")


# passing an argumnet to our function, 
goodDay("Harry")


# function with return

def hola(name, ending):
    print("Good Day, " + name)
    print(ending)
    return "ok"


a = hola("Harry", "Thanks")
print (a)