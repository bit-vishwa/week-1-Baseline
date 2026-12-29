

name = input("Name: ")
age = int(input("Age: "))
print(name, type(name), age, type(age))

# 1. Even or odd
n = int(input("Number: "))
print("Even" if n % 2 == 0 else "Odd")

# 2. Largest of three
print("Largest:", max(n, 10, 25) if n != 25 else 25)

# 3. Grade
mark = int(input("Mark: "))
if mark >= 90: print("Grade O")
elif mark >= 50: print("Pass")
else: print("Fail")

# 4. Multiplication table
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# 5. Sum with while loop
total, i = 0, 1
while i <= n:
    total += i
    i += 1
print("Sum:", total)





