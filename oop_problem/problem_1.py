# give dictonary name and other things and access dicyonary
class Dictionary:
    def __init__(self, name, marks):
        self.details = {
            "name": name,
            "marks": marks
        }

# Create object
s1 = Dictionary("John", 90)

# Access dictionary values
print(s1.details["name"])
print(s1.details["marks"])