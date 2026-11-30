# A bug almost every beginner writes at least once
colour = "green"

# WRONG: this prints "Primary colour!" even for green
if colour == "red" or "blue":
    print("Primary colour!")

# Python reads it as:  (colour == "red") or ("blue")
# and "blue" on its own counts as True (see 09_truthy_falsy.py)

# RIGHT: write the full comparison on both sides
if colour == "red" or colour == "blue":
    print("Red or blue!")
else:
    print("Some other colour")

# Another tidy way to do it
if colour in ("red", "blue"):
    print("Red or blue!")
