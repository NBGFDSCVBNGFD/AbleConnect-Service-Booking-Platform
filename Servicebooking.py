import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="AbleConnect"
)

cursor = conn.cursor()

user_id = 1
provider_id = 1
service_type_id = 1
coupon_id = 1
service_date = "2026-03-20"
time_slot = "10AM-11AM"
pickup = "Home"
drop_loc = "Clinic"

query = """
INSERT INTO Booking
(user_id, provider_id, service_type_id, coupon_id,
 service_date, time_slot, pickup_location, drop_location,
 total_amount, status)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

values = (user_id, provider_id, service_type_id, coupon_id,
          service_date, time_slot, pickup, drop_loc,
          450.00, "Pending")

cursor.execute(query, values)
conn.commit()

print("Booking placed successfully. ID:", cursor.lastrowid)

cursor.close()
conn.close()