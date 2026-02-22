# introduce concatenation which is the combination of variables into one string

first_name = 'Nyima'
last_name = 'Smith'
full_name = 'Marek Holly'

# there are 4 ways of concatenating in Python
# two old ways and two new ways

age = 25
# 'Happy Birthday Marek Holly, congrats on turning 36!'

# string addition
birthday_msg1 = 'Happy Birthday ' + first_name + ' ' + last_name + ', congrats on turning ' + str(age) + '!'
print(birthday_msg1)

# use the print function
print('Happy Birthday ', first_name, ' ', last_name, ', congrats on turning ', age, '!', sep='')

# the format method
birthday_msg3='Happy Birthday {} {}, congrats on turning {}!'.format(first_name,last_name,age)
print(birthday_msg3)

# the f-string
birthday_msg4 = f'Happy Birthday {first_name} {last_name}, congrats on turning {age}!'
print(birthday_msg4)