import hashlib

# Function to calculate hash of a file
def calculate_file_hash(file_path):
    hash_obj = hashlib.sha256()   # Using SHA-256 hash
    with open(file_path, "rb") as file:
        content = file.read()
        hash_obj.update(content)
    return hash_obj.hexdigest()

# Step 1: Ask user for file
file_path = input("Enter file path: ")

# Step 2: Calculate hash
file_hash = calculate_file_hash(file_path)

# Step 3: Show hash
print("File Hash (SHA-256):")
print(file_hash)
