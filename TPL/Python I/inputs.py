# let's add our final step: user inputs

first_name = input('What\'s your first name?\n')
last_name = input('What is your last name?\n')
potential_workplace = input('Where would you like to apply?\n')
potential_role = input('What role are you applying for?\n')

user_msg = f'Congrats {first_name} {last_name}, you have successfully applied to {potential_workplace} for the {potential_role} role. Hope you get an interview!'
print(user_msg)