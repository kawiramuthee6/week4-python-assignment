# A program that reads a file and writes a modified version to a new file.

with open("sample.txt", "r") as infile:
    content = infile.read()

# Modify content (example: lowerletter)
modified_content = content.lower()

# Write to new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("✅ File has been modified and saved as output.txt")
