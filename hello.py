def main():

    name = input("what's your name? ")
    name = name.title()
    name = name.strip()
    hello(name)

def hello(to = "bro"):
    print("hello, ", to)

main()