import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root123",
    "database": "AbleConnect"
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)


def user_booking_stats():
    """Returns each user's name and total booking count."""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT u.name, COUNT(b.booking_id) AS total_bookings
        FROM Users u
        LEFT JOIN Booking b ON u.user_id = b.user_id
        GROUP BY u.user_id, u.name
        ORDER BY total_bookings DESC
    """)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def revenue_stats():
    """Returns total confirmed revenue."""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT COALESCE(SUM(total_amount), 0) AS total_revenue
        FROM Booking
        WHERE status = 'Confirmed'
    """)
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result


def provider_rating_stats():
    """Returns providers sorted by average rating."""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT name, service_area, rating_avg, verified_status
        FROM Provider
        ORDER BY rating_avg DESC
    """)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def pwd_user_stats():
    """Returns count of PwD vs non-PwD users."""
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT is_pwd, COUNT(*) AS count
        FROM Users
        GROUP BY is_pwd
    """)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


# --- Run all stats ---
if __name__ == "__main__":
    print("=== User Booking Stats ===")
    for row in user_booking_stats():
        print(f"  {row['name']}: {row['total_bookings']} bookings")

    print("\n=== Revenue ===")
    rev = revenue_stats()
    print(f"  Total: ₹{rev['total_revenue']}")

    print("\n=== Provider Ratings ===")
    for row in provider_rating_stats():
        print(f"  {row['name']} ({row['service_area']}): {row['rating_avg']} ⭐")

    print("\n=== PwD Users ===")
    for row in pwd_user_stats():
        label = "PwD" if row['is_pwd'] else "Non-PwD"
        print(f"  {label}: {row['count']}")