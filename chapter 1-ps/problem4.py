import os

# Specify the directory path you want to list
# You can change this to any valid directory on your system
directory_path = "/"

try:
    # Get the list of files and directories
    contents = os.listdir(directory_path)
    
    print(f"Contents of directory '{directory_path}':")
    for item in contents:
        print(item)

except FileNotFoundError:
    print(f"Error: The directory '{directory_path}' does not exist.")
except PermissionError:
    print(f"Error: You do not have permissions to access '{directory_path}'.")
