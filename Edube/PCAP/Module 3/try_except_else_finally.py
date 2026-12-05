# Demonstrates the execution flow of try, except, else, and finally
# blocks for both a successful division and a ZeroDivisionError.

def f(x):
    try:
        x = x / x
    except ZeroDivisionError:
        print("a", end='')
    else:
        print("b", end='')
    finally:
        print("c", end='')


f(1)
f(0)
print()
