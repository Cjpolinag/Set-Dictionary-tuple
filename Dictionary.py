student = {
    "name": "Ana",
    "age": 20,
    "course": "IT"
}

print(student["name"]) 

#Activity 2

student = {"name": "Ana", "age": 20}

# 1. Add "grade": 95
student["grade"] = 95

# 2. Change age to 21
student["age"] = 21

print(student)

#Activity 3

car = {"brand": "Toyota", "model": "Corolla", "year": 2020}

# Loop through and print
for key, value in car.items():
    print(f"{key} : {value}")

#Activity 4 

# Create a dictionary of 3 people
phonebook = {
    "Joe": "555-0101",
    "Bob": "555-0202",
    "Charlie": "555-0303"
}

# Ask user for a name
name = input("Enter a name: ")

# Print the number
if name in phonebook:
    print(f"The number for {name} is {phonebook[name]}")
