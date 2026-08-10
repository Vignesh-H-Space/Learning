class ScopeTester:
    multiplier = 5

    try:
        list_comp = [multiplier * i for i in range(3)]
    except NameError:
        list_comp = [-1]

    try:
        gen_comp = list(multiplier * i for i in range(3))
    except NameError:
        gen_comp = [-2]
        
    def __init__(self):
        self.inst_comp = [self.multiplier * i for i in range(3)]

tester = ScopeTester()

print(ScopeTester.list_comp[0])
print(ScopeTester.gen_comp[0])
print(tester.inst_comp[1])

