#print("Hello world")
name = input("Please enter your name: ")
age = int(input("Enter your age: "))
Height =float(input(("Please Enter your height in feet: ")))
Favourite_Number =int(input("Please enter your Favourite number: "))


print("\nThank you ! Here is the information we collected:\n ")


print (f"name: {name} (type: {type(name)} \n memory addres:{id(name)})\n")
print (f"age: {age} (type: {type(age)} \n memoy addres: {id(age)})\n")
print (f"Height: {Height} (type: {type(Height)}\n memory addres: {id(Height)})\n")
print (f"Favourite_Number: {Favourite_Number} (type: {type(Favourite_Number)}\n memory addresh: {id(Favourite_Number)})\n")

birth_year = 2026 - age
print(f"your birthday year is approximately: \n{birth_year} (based on your {age}\n")
