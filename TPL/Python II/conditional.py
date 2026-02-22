# let's explore the conditional block (if block)


current_hour = 18
user_name = 'Marek'
greeting = ''

if current_hour < 0:
    greeting = f'Something went wrong {user_name}.'
elif current_hour < 12:
    greeting = f'Good Morning {user_name}!'
elif current_hour < 18:
    greeting = f'Good Afternoon {user_name}!'
elif current_hour < 24:
    greeting = f'Good Evening {user_name}!'
else:
    greeting = f'Something went wrong {user_name}.'

print(greeting)

# Challenges:
# 1) add a user name -> 'Good Morning user_name!'
# 2) there is actually one other numerical error, find and fix it
# 3) can you refactor this code (reorganize) so that it only uses
# one print function