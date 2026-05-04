#x = int(input("please input x: "))
#y = int(input("please input y: "))

#z = x + y

#print(z)
def main():
    x = int(input("what's x "))
    print("X squared is", square(x))

def square(n):
    return pow(n, 2)


main()