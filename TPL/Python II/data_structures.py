# data structures are just like variables but they hold more than
# one piece of data

# lists, tuples, sets, and dictionaries

# LISTS
coworkers = ['Marek','Nyima','Josh','Alex','Liane','David']
marek_info = ['Marek', 'Holly', 36, 1.86, True]

# list METHODS
coworkers.append('Kaylin')
print(coworkers)
coworkers.remove('David')
print(coworkers)
coworkers.pop()
coworkers.count('Marek')
# come up with some code that removes ALL of an element
coworkers.sort()
print(coworkers)
coworkers.reverse()
print(coworkers)

while coworkers.count('David') > 0:
  coworkers.remove('David')

for _ in range(0,coworkers.count('David')-1):
  coworkers.remove('David')

while 'David' in coworkers:
  coworkers.remove('David')

# TUPLES
# pretty much just lists, but they cannot be changed (immutable)
coworkers_tuple = ('Marek','Nyima','Josh','Alex','Liane')

# tuple METHODS
# there really aren't any, at least not ones that change the tuple
print(coworkers_tuple.count('Nyima'))
# coworkers_tuple.append('Kaylin') will not work

# SETS
# pretty much just lists, but with only unique values
coworkers_set = {'Nyima','Marek','Alex','David','Liane','Kaylin','David'}
print(coworkers_set)
unused_nums = {123,124,125,126,127,124}

# set METHODS
unused_nums.add(123)
unused_nums.add(128)
print(unused_nums)
unused_nums.remove(127)

# () - parenthases
# [] - brackets
# {} - braces

# DICTIONARIES
# pretty much just lists, but with each element being a key/value pair
marek_info_dict = {'first_name':'Marek',
                   'nickname':'MarkyMark',
                   'last_name':'Holly',
                   'age':36,
                   'height':1.86,
                   'loves_coffee':True}

# dictionary METHODS
marek_info_dict.update({'eye_colour':'Hazel'})
print(marek_info_dict)
marek_info_dict.update({'age':37})
print(marek_info_dict)

# using data structures
# we use an index
# we use [] to denote an index
print(coworkers[2])
print(coworkers)
print(coworkers_tuple[2])
print(coworkers_tuple)
print(marek_info_dict['first_name'])
print(marek_info_dict['age'])

# 'Happy Birthday Marek Holly, congrats for turning 36!'

marek_info = ['Marek', 'MarkyMark', 'Holly', 36, 1.86, True]
print(f'Happy Birthday {marek_info[0]} {marek_info[1]}, congrats on turning {marek_info[3]}!')
print(f'Happy Birthday {marek_info_dict["first_name"]} {marek_info_dict["last_name"]}, congrats on turning {marek_info_dict["age"]}!')

daily_chores = {'morning':['dusting','walking the dog','making coffee'],
                'afternoon':'work',
                'evening':['make dinner','walk the dog']}
print(marek_info_dict.keys())
print(daily_chores['morning'][2])