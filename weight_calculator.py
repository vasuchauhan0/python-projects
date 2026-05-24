# weight calculator

weight=float(input("enter your weight"))
unit=input("Kilograms or pound ? (K or L): ")

if unit=="K" or unit=="k":
    weight=weight*2.205
    unit="libs"
elif unit=="L" or unit=="l":
    weight=weight/2.205
    unit="kg"
else:
    print(f"{unit} is not valid")

print(f"your waight is {weight} {unit}")
