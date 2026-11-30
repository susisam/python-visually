# bool() shows how Python treats a value inside an if
print(bool("blue"))   # True   any text that isn't empty
print(bool(""))       # False  empty text
print(bool(42))       # True   any number that isn't zero
print(bool(0))        # False
print(bool(None))     # False

# "Truthy" values act like True, "falsy" values act like False
name = ""
if name:
    print(f"Hello, {name}!")
else:
    print("You didn't type a name")
