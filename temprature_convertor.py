
unit=input("Is the temprature is in celsius or Fahrenheit (C/F)")
temp=float(input("enter the temrature: "))

if unit=="C" or unit=="c":
    temp=round((9*temp) / 5+32,1)
    print(f"The temprature in  Fahrenheit is {temp} F")
elif unit=="F" or unit=="f":
    temp=(temp-32)
    print(f"The temprature in celsius is {temp} C")
else:
    print(f"{unit} is an invalid unit of measurement ")