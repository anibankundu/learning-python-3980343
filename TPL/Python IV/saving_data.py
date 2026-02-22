# let's try and save our data somewhere other than memory
# normally -> we would spin up a SQL server, create a database
# and we would put info or data into that database

# in our case -> JSON (JavaScript Object Notation)

import json
import os

url = os.path.join('TPL', 'obie_data.json')

with open(url,'r') as f:
    sample_data = json.load(f)

# do something with your data
sample_data.update({'age':8}) # updating age
sample_data['age'] # accessing age

f = open(url,'w')
json.dump(sample_data,f,indent=4,sort_keys=True)
f.close()

# Challenge:
'''
Can you find a way to save a custom class object to JSON?
Copy and paste your Book class into a separate file and then
create an object and try to save it into JSON. You'll notice
that custom objects don't have a default way of saving into
the JSON format. Can you think of a way to save even custom
objects into JSON? You'll have to think outside the box and
there are quite a few ways to do it.
'''

from classes_objects_adv import Book
my_book =[ Book('The Great Gatsby','F. Scott Fitzgerald','Fiction',123456789,3), 
    Book('To Kill a Mockingbird','Harper Lee','Fiction',987654321,5) ,
    Book('1984','George Orwell','Dystopian',192837465,4) ,
    Book('Pride and Prejudice','Jane Austen','Romance',564738291,2)]

# print([vars(book) for book in my_book])

url = os.path.join('TPL', 'book_data.json')

with open(url,'w',  encoding="utf-8") as f:
    #json.dump(vars(my_book),f,indent=4,sort_keys=True)  
    json.dump([book.__dict__ for book in my_book],f,indent=4,sort_keys=True) 
    # this is the same as vars() but it's a method of the object itself

with open(url,'r',  encoding="utf-8") as f:
    book_data = json.load(f)
print(book_data)


