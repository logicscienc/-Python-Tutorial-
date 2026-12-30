friends = ["Apple", "Orange", 5, 345.06, False, "Aakash", "Rohan"]

print(friends)
print(len(friends))

friends.append("Harry")  # used to add something at the end of the list

print(friends)

L1 = [1, 8, 7, 2, 21, 15]

L1.sort()  # update the list in accending order.
print(L1)
L1.reverse()  # update the list to reverse order.
print(L1)
L1.insert(3,8) # This will add 8 at 3 index
print(L1)
L1.pop(2)   # Will delete element at index 2 and return its value.
print(L1)
L1.remove(21)  # will remove 21 froom the list.
print(L1)