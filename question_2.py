# program to Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.

filename = input("Enter the filename to open: ")

try:
     
     # Try to open the file in read mode
     with open(filename, "r") as f:
        print("File contents:\n")
        print(f.read())

# If the file is not found
except FileNotFoundError:
    print("❌ Error: The file does not exist.")

# If the user has no permission to open the file
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")

# If any other error happens
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")
