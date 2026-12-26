name = "Anjuuuuuu"

# 1. len() function = This function returns the length if the starings.
print(len(name)) 

# 2. string.endswith("uuu") = This function tells whether the variable string ends with the string "uuu" or not. If string is "Anjuuuuuu", it returns true for "uuu" since Anjuuuuuu ends with uuu.


MyString = "Anjuuuuuu"
MyString.endswith("uuu")
print(MyString.endswith("uuu"))

# similarly

print(MyString.startswith("An"))

# capitalize the first charactor
# string.capitalize() = This function capitalize the first character of a given string.

print(name.capitalize())

# string.find(word) = This function friends a word and returns the index of first occurrence of that word in the string

s="hello world"
index = s.find("word")
print(index) # Output: 6

# string.replace(old word, new word) = This function replace the old word with new word in the entire string

replaced_string=s.replace("world", "Python")

print(replaced_string) # Output: "hello Python"



