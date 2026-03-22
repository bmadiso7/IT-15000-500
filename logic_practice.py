# Bryant Madison
# 3/22/2026

# 1. Basic Selection Structure
print("---- Task 1: Driving Eligibility ----")
age = int(input("Enter your age: "))

if age >= 16:
    print("You are eligible to get a driver's permit.")
else:
    print("You are not eligible for a driver's permit yet.")

print()


# 2. Relational Comparison Operators
print("---- Task 2: Number Comparison ----")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"{num1} == {num2}: {num1 == num2}")
print(f"{num1} != {num2}: {num1 != num2}")
print(f"{num1} < {num2}: {num1 < num2}")
print(f"{num1} > {num2}: {num1 > num2}")
print(f"{num1} <= {num2}: {num1 <= num2}")
print(f"{num1} >= {num2}: {num1 >= num2}")

print()


# 3. AND Logic
print("---- Task 3: Course Passing ----")
score = int(input("Enter your test score: "))
attendance = int(input("Enter your attendance percentage: "))

if score >= 70 and attendance >= 80:
    print("You passed the course.")
else:
    print("You did not pass the course.")

print()


# 4. OR Logic
print("---- Task 4: Gym Access ----")
has_membership = input("Do you have a gym membership? (yes/no): ").lower()
has_guest_pass = input("Do you have a guest pass? (yes/no): ").lower()

if has_membership == "yes" or has_guest_pass == "yes":
    print("You may enter the gym.")
else:
    print("Access denied. You need a membership or guest pass.")

print()


# 5. NOT Logic
print("---- Task 5: Account Access ----")
is_suspended = input("Is your account suspended? (yes/no): ").lower()

if not is_suspended == "yes":
    print("You may access your account.")
else:
    print("Access denied due to suspension.")

print()


# 6. Combining AND/OR with Precedence
print("---- Task 6: Job Qualification ----")
experience = int(input("Enter years of experience: "))
certifications = int(input("Enter number of certifications: "))
degree = input("Do you have a college degree? (yes/no): ").lower()

if experience >= 3 and (certifications >= 2 or degree == "yes"):
    print("You qualify for the job.")
else:
    print("You do not qualify for the job.")