# Implements a basic Last-In, First-Out (LIFO) stack using a class
# with push and pop operations.

class Stack:
    def __init__(self):
        self.__stack = []

    def push(self, val):
        self.__stack.append(val)

    def pop(self):
        val = self.__stack[-1]
        del self.__stack[-1]
        return val


s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s.pop())
print(s.pop())
