# Initialize dictionary
test_dict = {'codingal' : 2, 'is' : 2, 'best' : 2, 'for': 2, 'Coding' : 1}

# printing original dictionary
print("The original dictonary : " + str(test_dict))

# Initialize value
k = 2

#using loop
# Selective key values in dictionary
res = 0
for key in test_dict:
    if test_dict[key] == k:
        res = res + 1

# printing result
print("Frequency of k is : " + str(res))