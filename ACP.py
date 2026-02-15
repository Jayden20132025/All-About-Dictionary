# Test dictionary
test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

# Print the dictionary
print("Test Dictionary:", test_dict)

# Ask the user to enter the value they want to check
value_to_check = int(input("Enter the value to check its frequency: "))

# Count how many times the value appears in the dictionary
frequency = list(test_dict.values()).count(value_to_check)

# Print the frequency
print("The frequency of", value_to_check, "is:", frequency)
