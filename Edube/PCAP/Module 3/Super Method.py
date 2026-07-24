class Grandparent:
    def greet(self): 
        return "Hello from Grandparent!"

class Parent(Grandparent):
    def greet(self): 
        return "Hello from Parent!"

class Child(Parent):
    def greet(self):
        return super(Parent, self).greet()

kid = Child()

print(kid.greet())