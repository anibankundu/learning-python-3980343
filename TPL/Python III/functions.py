# let's make our own custom functions

# let's start super simple
# a simple custom function
def say_hello():
    print('Hello there!')
    print('Welcome to Python.')
    print('Hope you are enjoying it so far.')

say_hello()
say_hello()
say_hello()

# another simple function, but this time with arguments
def say_hi(name = 'Marek',subject = 'Python'):
    print(f'Hello there {name}!')
    print(f'Welcome to {subject}.')
    print('Hope you are enjoying it so far.')

say_hi('Marek')
say_hi('Kaylin','Digital Painting')
say_hi('Nyima','Da Vinci Resolve')

# another simple function, but this time with a return
def add(num1,num2):
    sum = num1 + num2
    return sum

add(4,5)
answer = add(4,5)
answer2 = add(5,8)
print(f'The answer is {answer}')
print(f'The answer2 is {answer2}')

def greeting(first_name,last_name):
    custom_greeting = f'Hi there {first_name} {last_name}!'
    return custom_greeting

marek_greeting = greeting('Marek','Holly')
print(marek_greeting)