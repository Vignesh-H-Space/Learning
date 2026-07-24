class Grandparent:
    def greet(self): 
        return "Hello from Grandparent!"

class Parent(Grandparent):
    def greet(self): 
        return "Hello from Parent!"
