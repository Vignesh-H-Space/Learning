class Caterpillar:
    def move(self):
        return "Crawling slowly..."

class Butterfly:
    def move(self):
        return "Flying high!"

bug = Caterpillar()

bug.__class__ = Butterfly

print(bug.move())