# Program 3: Store numbers in an array and sort them in ascending order

# Store the given numbers in an array
numbers = [2.5, 7.0, 6.0, 5.8, 1.5, 9.5, 10.5]

# Display the original array
print("--- Original Array ---")
print(f"Numbers: {numbers}")

# Sort the array in ascending order (lowest to highest)
# Using bubble sort - a simple sorting method for beginners
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        # If the current number is greater than the next number, swap them
        if numbers[i] > numbers[j]:
            # Swap the values
            temp = numbers[i]
            numbers[i] = numbers[j]
            numbers[j] = temp

# Display the sorted array
print("\n--- Sorted Array (Ascending Order) ---")
print(f"Numbers: {numbers}")
