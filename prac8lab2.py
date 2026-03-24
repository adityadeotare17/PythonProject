# Take file names from user
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")

# Open source file
with open(source, "r") as f:
    lines = f.readlines()

# Remove comments and store
new_lines = []
for line in lines:
    stripped = line.strip()
    if not stripped.startswith("#") and stripped != "":
        new_lines.append(line)

# Write into destination file
with open(destination, "w") as f:
    f.writelines(new_lines)

# Display contents of both files
print("\n--- Source File Content ---")
with open(source, "r") as f:
    print(f.read())

print("\n--- Destination File Content (No Comments) ---")
with open(destination, "r") as f:
    print(f.read())