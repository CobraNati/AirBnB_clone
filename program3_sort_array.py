# Program 3: Store numbers in an array and sort them in ascending order

# Store the given numbers in an array
numbers = [2.5, 7.0, 6.0, 5.8, 1.5, 9.5, 10.5]

# Display the original array
print("Original array:")
print(numbers)

# Sort the array in ascending order using bubble sort
# Bubble sort compares adjacent elements and swaps them if they're in wrong order
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        # If current number is greater than next number, swap them
        if numbers[i] > numbers[j]:
            # Swap the values
            temp = numbers[i]
            numbers[i] = numbers[j]
            numbers[j] = temp

# Display the sorted array
print("\nSorted array (ascending order):")
print(numbers)

# Display each number on a separate line for better readability
print("\nSorted numbers:")
for num in numbers:
    print(num)
