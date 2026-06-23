import sqlite3

conn = sqlite3.connect("users26.db")

cursor = conn.cursor()

cursor.execute(
    """
    UPDATE Users
    SET name = 'Sriraj'
    WHERE id = 1
    """
)

conn.commit()

print("Record Updated")