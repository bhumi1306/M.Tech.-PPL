print("\n1. ARITHMETIC OPERATORS:")
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))

print(f"a = {a}, b = {b}")
print(f"Addition (a + b) = {a + b}")
print(f"Subtraction (a - b) = {a - b}")
print(f"Multiplication (a * b) = {a * b}")
print(f"Division (a / b) = {a / b}")
print(f"Floor Division (a // b) = {a // b}")
print(f"Modulus (a % b) = {a % b}")
print(f"Exponentiation (a ** b) = {a ** b}")

print("\n2. COMPARISON/RELATIONAL OPERATORS:")
x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")
print(f"x != y: {x != y}")
print(f"x > y: {x > y}")
print(f"x < y: {x < y}")
print(f"x >= y: {x >= y}")
print(f"x <= y: {x <= y}")

print("\n3. LOGICAL OPERATORS:")
p = True
q = False

print(f"p = {p}, q = {q}")
print(f"p and q: {p and q}")
print(f"p or q: {p or q}")
print(f"not p: {not p}")

print("\n4. BITWISE OPERATORS:")
m = 12 
n = 10 

print(f"m = {m} (Binary: {bin(m)}), n = {n} (Binary: {bin(n)})")
print(f"m & n (AND): {m & n} (Binary: {bin(m & n)})")
print(f"m | n (OR): {m | n} (Binary: {bin(m | n)})")
print(f"m ^ n (XOR): {m ^ n} (Binary: {bin(m ^ n)})")
print(f"~m (NOT): {~m}")
print(f"m << 2 (Left Shift): {m << 2}")
print(f"m >> 2 (Right Shift): {m >> 2}")

print("\n5. ASSIGNMENT OPERATORS:")
num = 50

print(f"num = {num}")
num += 10 
print(f"After += 10: num = {num}")

num -= 5  
print(f"After -= 5: num = {num}")

num *= 2  
print(f"After *= 2: num = {num}")

num /= 4 
print(f"After /= 4: num = {num}")

num //= 3 
print(f"After //= 3: num = {num}")

print("\n6. IDENTITY OPERATORS:")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 = {list1}")
print(f"list2 = {list2}")
print(f"list3 = list1")
print(f"list1 is list2: {list1 is list2}")
print(f"list1 is list3: {list1 is list3}")
print(f"list1 is not list2: {list1 is not list2}")

print("\n7. MEMBERSHIP OPERATORS:")
fruits = ["apple", "banana", "cherry"]
print(f"fruits = {fruits}")
print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'orange' in fruits: {'orange' in fruits}")
print(f"'banana' not in fruits: {'banana' not in fruits}")

print("\n" + "=" * 50)