import requests
from collections import Counter

# Step 1: Read log file
with open("logs.txt", "r") as file:
    logs = file.readlines()

# Step 2: Extract ERROR logs
errors = []
for line in logs:
    if "ERROR" in line:
        errors.append(line.strip())

# Step 3: Remove duplicates (SET)
unique_errors = set(errors)

# Step 4: Count occurrences
error_count = Counter(errors)

# Step 5: Print results
print("Unique Errors:")
for err in unique_errors:
    print("-", err)

print("\nError Count:")
for err, count in error_count.items():
    print(f"{err}: {count}")

# Step 6: Send data to API (dummy)
data = {
    "total_errors": len(errors),
    "unique_errors": list(unique_errors)
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)

print("\nAPI Response:", response.status_code)