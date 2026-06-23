import requests
import sqlite3

# Connect to database
conn = sqlite3.connect("users26.db")

cursor = conn.cursor()

# Call API
response = requests.get(
    "https://jsonplaceholder.typicode.com/users"
)

users = response.json()

# Insert each user
for user in users:

    cursor.execute(
        """
        INSERT INTO Users
        VALUES (?, ?, ?)
        """,
        (
            user["id"],
            user["name"],
            user["email"]
        )
    )

# Save changes
conn.commit()

print("10 Users Inserted Successfully")