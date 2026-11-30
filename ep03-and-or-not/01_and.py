# Episode 3 - and
# Code & Curious: Python, Visually

# The roller coaster rule: at least 120 cm tall AND at least 8 years old.
height = 130
age = 7

# The long way, one if inside another. It works, but it gets deep fast.
if height >= 120:
    if age >= 8:
        print("Enjoy the ride!")

# The clean way: and joins both questions into one condition.
# It's True only when BOTH sides are True.
if height >= 120 and age >= 8:
    print("Enjoy the ride!")
else:
    print("Sorry, not yet")

# The full truth table for and
print(True and True)     # True
print(True and False)    # False
print(False and True)    # False
print(False and False)   # False
