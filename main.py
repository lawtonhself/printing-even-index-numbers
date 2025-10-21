# Exercise 3: Print characters present at an even index number
# Write a Python code to accept a string from the user and display characters present at an even index number.
# For example, str = "PYnative". so your code should display ‘P’, ‘n’, ‘t’, ‘v’.

# assigns OG_STRING to user input
OG_STRING = input("Original String is ")
print("Printing only even index chars")
# Gets the lenght of the user input string so it can be used in the range function of the for loop
RANGE_COUNT = len(OG_STRING)

for i in range(RANGE_COUNT):
    # only prints the index of a string if the index is even
    if i % 2 == 0:
        print(OG_STRING[i])
