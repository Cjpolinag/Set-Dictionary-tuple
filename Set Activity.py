#Activity 1

numbers = [1, 2, 2, 3, 4, 4, 5]

# Convert to set and print unique values
unique_numbers = set(numbers)
print(unique_numbers) 
# Output: {1, 2, 3, 4, 5}

#Activity 2

fruits = {"apple", "banana"}

fruits.add("orange")

fruits.remove("banana")

print(fruits)

#Activity 3

A = {1, 2, 3}
B = {3, 4, 5}

# Find union (All elements from both sets)
union_res = A.union(B) # or A | B
print(f"Union: {union_res}") 

# Find intersection (Only elements found in both)
intersect_res = A.intersection(B) # or A & B
print(f"Intersection: {intersect_res}")

#Activity 4

classA = {"John", "Ana", "Mark"}
classB = {"Ana", "Mark", "Liza"}

both_classes = classA.intersection(classB)
print(f"Students in both: {both_classes}")

all_students = classA.union(classB)
print(f"All students: {all_students}")
