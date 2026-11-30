# Raises an Exception with multiple positional arguments and prints
# the length of the e.args tuple inside the except block.

try:
    raise Exception(1, 2, 3)
except Exception as e:
    print(len(e.args))
