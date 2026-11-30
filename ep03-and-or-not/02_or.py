# or is True when AT LEAST ONE side is True
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("No school today!")

# The truth table for or
print(True or True)      # True  (both is fine, this is an "inclusive" or)
print(True or False)     # True
print(False or True)     # True
print(False or False)    # False
