# Read the text file
file = open("input.txt", "r")

# Read the content
text = file.read()

# Tokenize the content
tokens = text.split()

# Display tokens with token numbers
print("Token Number\tToken")
print("-------------------------")

for i, token in enumerate(tokens, start=1):
    print(i, "\t\t", token)

# Close the file
file.close()
