# Print a welcome message
print("Welcome to the largest and smallest number finder!")

# Get 3 number inputs and validate
# Store the numbers in a list called numbers
numbers = []

# Loop 3 times to get 3 number inputs
for i in range(3):
    # Loop until a valid number is entered
    while True:
        # Try to get a number input
        try:
            # Get a number input and store it in the list
            num = float(input(f"Enter number {i+1}: "))
            # If the number is a whole number, convert it to an int
            if num.is_integer():
                num = int(num)
            # Append the number to the list
            numbers.append(num)
            # Break out of the loop if the input is valid
            break
        except ValueError:
            # Print an error message if the input is not valid
            print("Invalid input. Please enter a number.")

# Use the max() and min() functions to print the largest and smallest numbers
print(f"Largest number: {max(numbers)}")
print(f"Smallest number: {min(numbers)}")