# let's explore this whole 'object' thing
# we've used objects already

greeting = 'Hello there'
age = 36
# individual uses are objects

# a class is a broad definition of our objects
# classes: string, integer, float, list, dictionary

# when our default Python classes (types) are not quite enough
# we can create our own custom classes (types)

# real world object: my dog Obie
# attributes: the data we know about our object
# breed, size, weight, name, temperment, colour, etc.
# methods: the things my object can do
# bark(), eat(), sleep(), play(), fetch(), sit(), etc.
# class: Dog

# let's create a Book class
class Book():
    def __init__(self,title,author,genre,barcode,location='TRL'):
        self.title = title
        self.author = author
        self.genre = genre
        self.barcode = barcode
        self.location = location
        self.status = 'Checked In'
    
    def check_out(self):
        self.status = 'Checked Out'

    def check_in(self,new_location):
        self.status = 'Checked In'
        if new_location != self.location:
            self.transit(new_location)

    def transit(self,destination):
        self.status = 'In Transit'
        self.location = destination

# testing code
book1 = Book('The Hobbit','J.R.R. Tolkien', 'Fantasy', 3712319183479123)
book2 = Book('Catcher in the Rye','J.D. Salinger', 'YA', 18273461287368172, 'LO')
print(book1.title)
print(book2.title)
print(book2.location)
print(book1.location)
print(book1.status)
book1.check_out()
print(book1.status)
print(book2.status)
book1.check_in('TRL')
print(book1.status)
print(book1.location)
print(vars(book1))

# Challenge:
# create a new class for Magazines