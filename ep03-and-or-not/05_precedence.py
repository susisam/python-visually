# Order of work: not first, then and, then or
# (a bit like maths doing * before +)
print(True or False and False)      # True
# Python reads it as: True or (False and False)  ->  True or False  ->  True

# Brackets always go first, so use them to make your meaning obvious
print((True or False) and False)    # False

# A real example: 12 or older OR with an adult, AND tall enough
age = 10
with_adult = True
height = 125

if (age >= 12 or with_adult) and height >= 120:
    print("You can ride!")
