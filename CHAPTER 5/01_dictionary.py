# why we even need dictionary: because just imagin we have millions of data stored like the below example and we have to find the marks of one perticular person then we just have to write his or her name and we will get the marks, lookup becomes easy just an order of 1.

# PROPERTIES OF PYTHON DICTIONARIES
# 1. It is unordered.
# 2. It is mutable.
# 3. It is indexed.
# 4. Cannot contain duplicate keys.
marks = {"key": "value",
    "Harry": 100,
    "Shubham": 56,
    "Rohan": 23,
    "list": [1, 2, 8]
}

d={}   # creates an empty dictionary
 
print(marks, type(marks))

print(marks["Harry"])

print(marks["key"]) # prints "value"
print(marks["list"]) # prints [1, 2, 8]

len(marks)
