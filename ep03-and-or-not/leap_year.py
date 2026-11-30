# Mini project: Leap Year Checker | Code & Curious: Python, Visually Ep 3
#
# The rule:
#   divisible by 4 and NOT by 100  -> leap year
#   ...unless divisible by 400     -> leap year after all

year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# Try 2024 (leap), 1900 (not leap), 2000 (leap), 2100 (not leap)
