# Open source file in read mode
with open("input.txt", "r") as f:
    content = f.read()

# Convert to uppercase
upper_content = content.upper()

# Write into new file
with open("output.txt", "w") as f:
    f.write(upper_content)

print("Content copied in uppercase successfully!")