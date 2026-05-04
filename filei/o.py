name = []

for i in range(3):
    name.append(input("what is your name: "))
for names in sorted(name):
    print(f"hello, {name}")

file = open("o.txt", "w")
file.write(names)
file.close()