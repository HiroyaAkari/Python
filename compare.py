x = int(input("what's x: "))
y = int(input("what's y: "))

if x < y:
    print("x is less than y")
elif x > y: 
    print("x is more than y")
else:
    print("x is equal y")

x = int(input("what's x: "))
y = int(input("what's y: "))

if x < y or x > y: 
    print("x and y is not equal: ")
else: 
    print("y and x are equal: ")