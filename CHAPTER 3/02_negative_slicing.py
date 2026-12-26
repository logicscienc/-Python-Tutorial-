name="Harry"


print(name[0:3])

print(name[-4:-1])
# both line 6 and line 8 will return same thing so, in string indexing starts in negative from right end.
print(name[1:4])

print(name[:4]) # if nothing is written on the left that mean it is 0
print(name[1:]) # if nothing is written on the right that mean it is length-1
print(name[:]) # so here it will be 0 to length-1


# Slicing with skip value: we can provide a skip value as a part of our slice like this:

word = "amazing"
# here what is happening is first we slice it with 1st index and upto 6 excluding and then skip every 2 characters.
word[1:6:2]  # "mzn"

