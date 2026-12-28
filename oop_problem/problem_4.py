# access method
class man:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("name: ", self.name)


s1 = man("gaisbs")
s1.display()
