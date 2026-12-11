# Defines a generator function using yield and iterates over it
# in a for loop to print each generated value.

def my_fun():
    for num in range(3):
        yield num


for i in my_fun():
    print(i)
