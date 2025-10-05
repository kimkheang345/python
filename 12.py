numbers = [1 , 2 , 3 , 4 , 5]

print("Original list: ", numbers)

numbers.append(6)
print("After append(6): " , numbers)

numbers.insert(0, 0)
print("After insert(0, 0): " , numbers)

numbers.remove(3)
print("After remove(3):  " , numbers)

popped = numbers.pop()
print("Popped element:" , popped )

print("After pop():" , numbers)

numbers.reverse()
print("After reverse():" , numbers)