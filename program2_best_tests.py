# Program 2: Read 6 test values and select the 3 best (highest) test values

# Create an empty array to store test scores
test_scores = []

# Read 6 test values from the user
print("Please enter 6 test scores:")
for i in range(6):
    score = float(input(f"Enter test score {i + 1}: "))
    test_scores.append(score)

# Display all test scores
print("\n--- All Test Scores ---")
print(f"Your test scores: {test_scores}")

# Sort the test scores in descending order (highest to lowest)
# We'll use a simple sorting method
sorted_scores = []
for score in test_scores:
    sorted_scores.append(score)

# Sort in descending order (bubble sort - simple for beginners)
for i in range(len(sorted_scores)):
    for j in range(i + 1, len(sorted_scores)):
        if sorted_scores[i] < sorted_scores[j]:
            # Swap the values
            temp = sorted_scores[i]
            sorted_scores[i] = sorted_scores[j]
            sorted_scores[j] = temp

# Select the top 3 best scores
best_3_scores = []
for i in range(3):
    best_3_scores.append(sorted_scores[i])

# Display the results
print("\n--- Results ---")
print(f"All scores sorted (highest to lowest): {sorted_scores}")
print(f"Top 3 best test scores: {best_3_scores}")
