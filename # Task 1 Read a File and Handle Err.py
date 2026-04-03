# Task 1: Read a File and Handle Errors

try:
    # Open the file in read mode
    with open("sample.txt", "r") as file:
        print("File content:\n")
        
        # Read and print line by line
        for line in file:
            print(line.strip())

# Handle file not found error
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")

# Handle any other unexpected errors
except Exception as e:
    print("An unexpected error occurred:", e)