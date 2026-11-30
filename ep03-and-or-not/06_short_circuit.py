# Short-circuit evaluation: Python stops as soon as it knows the answer.
#   False and ...  is always False, so the right side is skipped
#   True or ...    is always True, so the right side is skipped

x = 0

# Without the first check, 10 / x would crash with ZeroDivisionError.
# Because x != 0 is False, Python never runs the division.
if x != 0 and 10 / x > 2:
    print("Big!")
else:
    print("Skipped the risky division safely")
