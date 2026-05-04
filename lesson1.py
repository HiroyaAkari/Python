print("hello world")

name = input("what is your name ")
#we remove white space here;
name = name.strip().title()

first, last = name.split(" ")

#it become a string now; 
print(f"hello, {first}")
