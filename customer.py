import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="AbleConnect"
)

cursor = conn.cursor()

query = """
SELECT u.name, COUNT(b.booking_id) AS total_bookings
FROM Users u
LEFT JOIN Booking b ON u.user_id = b.user_id
GROUP BY u.user_id, u.name
"""

cursor.execute(query)

for row in cursor.fetchall():
    print("User:", row[0], "Bookings:", row[1])

cursor.close()
conn.close()