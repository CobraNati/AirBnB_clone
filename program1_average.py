# Program 1: Read n numbers, compute average, and count how many are below average

# Ask user how many numbers they want to enter
n = int(input("How many numbers do you want to enter? "))

# Create an empty array to store the numbers
numbers = []

# Read n numbers from the user
print(f"Please enter {n} numbers:")
for i in range(n):
    num = float(input(f"Enter number {i + 1}: "))
    numbers.append(num)

# Calculate the sum of all numbers
total = 0
for num in numbers:
    total = total + num

# Calculate the average
average = total / n

# Count how many numbers are below the average
count_below_average = 0
for num in numbers:
    if num < average:
        count_below_average = count_below_average + 1

# Display the results
print("\n--- Results ---")
print(f"The numbers you entered: {numbers}")
print(f"Total sum: {total}")
print(f"Average: {average}")
print(f"Numbers below average: {count_below_average}")
