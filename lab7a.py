import hashlib, os

def hash_data(data):
    return hashlib.sha256(data).hexdigest(), hashlib.md5(data).hexdigest()

print("=== Hash Function Demo ===\n1. Hash a String\n2. Hash a File")
choice = input("Enter choice (1 or 2): ")

if choice == '1':
    text = input("Enter text: ").encode()
    sha, md5 = hash_data(text)
elif choice == '2':
    path = input("Enter file path: ")
    if not os.path.exists(path):
        print("File not found!"); exit()
    with open(path, 'rb') as f:
        data = f.read()
    sha, md5 = hash_data(data)
else:
    print("Invalid choice!"); exit()

print(f"\nSHA-256: {sha}\nMD5:     {md5}")