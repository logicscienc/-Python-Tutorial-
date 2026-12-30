# Default argument: here in the below examole ending is a default argument, so even if someone do not provide any second argument during function call then default value of ending will works.

def goodDay(name, ending="Thank you"):
    print(f"Good Day, {name}")
    print(ending)


goodDay("Harry", "Thanks")

goodDay("Rohan")