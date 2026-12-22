import csv
import json
import requests
from dotenv import load_dotenv
import os

# --- Load API_KEY from .env ---
load_dotenv()
api_key = os.getenv("API_KEY")
print("API_KEY loaded:", "Yes" if api_key else "No")

# --- 1. Read CSV with DictReader ---
employees = []
with open("employees.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # salary is string in csv, change to int
        row["salary"] = int(row["salary"])
        row["id"] = int(row["id"])
        employees.append(row)

print(f"Rows read: {len(employees)}")

# --- 2. Write employees.json ---
with open("employees.json", "w") as f:
    json.dump(employees, f, indent=2)

# --- 3. High earners > 50000 -> high_earners.csv ---
high_earners = [e for e in employees if e["salary"] > 50000]
print(f"High earners: {len(high_earners)}")

with open("high_earners.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id","name","department","salary","city"])
    writer.writeheader()
    writer.writerows(high_earners)

# --- 4. API - GET users with timeout=5 ---
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5)
    response.raise_for_status()
    users = response.json()

    # Print first 3 users
    for u in users[:3]:
        print(f"{u['id']} - {u['name']} - {u['email']}")

    # Parse nested JSON with .get() - safe way
    first_user = users[0]
    city = first_user.get("address", {}).get("city", "Unknown")
    company = first_user.get("company", {}).get("name", "Unknown")
    print(f"First user lives in: {city}, Company: {company}")

    # Save to users.json
    with open("users.json", "w") as f:
        json.dump(users, f, indent=2)
    print("Saved users.json")

except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: No internet connection")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

# --- 5. Handle 404 on /users/9999 ---
try:
    r2 = requests.get("https://jsonplaceholder.typicode.com/users/9999", timeout=5)
    if r2.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        print(r2.json())
except requests.exceptions.Timeout:
    print("Timeout on 9999")
except requests.exceptions.ConnectionError:
    print("Connection Error on 9999")

print("Task-18 Done")