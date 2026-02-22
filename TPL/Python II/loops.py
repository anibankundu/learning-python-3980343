# we can use loops to run a block more than once
# while and for loops

# I want to create a multiplication table

# manual way
factor = 6
counter = 10
print(f'{factor} x {counter} = {factor*counter}')
counter = counter + 1
print(f'{factor} x {counter} = {factor*counter}')
counter = counter + 1
print(f'{factor} x {counter} = {factor*counter}')
counter = counter + 1

# while loop
factor = 8
counter = 1
while counter <= 10:
    print(f'{factor} x {counter} = {factor*counter}')
    counter += 1

# for loop
factor = 1246

for num in range(0,11): # 0,1,2,3,4,5,6,7,8,9,10
    print(f'{factor} x {num} = {factor*num}')

# When to use each one?
# Ask myself: Do I know how many times my loop will run?
# YES -> use a for loop
# NO -> use a while loop