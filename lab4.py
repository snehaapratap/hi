import os
import re

def check_file(file_path):
    issues = []
    with open(file_path, 'r', errors='ignore') as f:
        for num, line in enumerate(f, 1):
            # Detect possible SQL injection
            if "SELECT" in line and "+" in line:
                issues.append((file_path, num, "Possible SQL Injection"))
            
            # Detect possible Cross-Site Scripting (XSS)
            if "<script>" in line.lower():
                issues.append((file_path, num, "Possible XSS"))
            
            # Detect hardcoded secrets
            if any(word in line.lower() for word in ["password", "key", "token"]):
                issues.append((file_path, num, "Hardcoded Secret"))
            
            # Detect risky eval usage
            if "eval(" in line:
                issues.append((file_path, num, "Uses eval() - Risky"))
            
            # Detect command execution risks
            if "os.system" in line or "subprocess.call" in line:
                issues.append((file_path, num, "Command Execution Risk"))
    return issues


# Ask user for folder to scan
folder = input("Enter folder path: ")

found = []

# Walk through the folder and scan files
for root, dirs, files in os.walk(folder):
    for name in files:
        if name.endswith(('.py', '.js', '.html', '.php')):
            found += check_file(os.path.join(root, name))

# Print report
if found:
    for f, n, i in found:
        print(f"File: {f} | Line: {n} | Issue: {i}")
else:
    print("No issues found!")
