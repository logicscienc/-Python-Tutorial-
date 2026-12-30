marks = {"key": "value",
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Harry"
}

print(marks.items())   # Return a list of (key, value)tuples.
print(marks.keys())   # Returns a list containing dictionary's keys

print(marks.values())
marks.update({"Harry": 99, "Renuka": 100})  # Updates the dictionary with supplied key-value pairs.

print(marks.get("Harry"))

# or

print(marks["Harry"])   # these two lines will return the same thing, but what is the difference, if we write a different key which doesnot even exists then get will return None and the second one will return an error.