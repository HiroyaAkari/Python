def main():

    x = int(input("what's x? "))
## is_even(x) act as a function similar to c and c++
    if is_even(x): 
         print("even")
    else:    
        print("Odd")

def is_even(n):
    if n % 2 == 0:
        return True
    else: 
        return False

main()
