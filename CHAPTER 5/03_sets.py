# PROPERTIES OF SETS
# 1. Sets are unordered => Element's order doesn't matter
# 2. Sets are unindexed => Cannot access elements by Index
# 3. There is no way to change items in sets
# 4. Sets cannot contain duplicate values.

e = set()  # Don't use s = {} as it will create an empty dictionary.

# in sets elements do not repeats also while printing it doesnot follow the order.
s = {1, 5, 32, 54, 5, 5, 5, "Harry"}

print(s, type(s))

s.add(566)
print(s, type(s))

len(s)  # Returns the length of set
s.remove(5) # Update the set s and removes 5 from s
s.clear # empties the set s


