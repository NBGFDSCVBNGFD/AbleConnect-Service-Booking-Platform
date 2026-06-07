from flask import Flask, render_template, request, jsonify, session, redirect
import mysql.connector
import bcrypt

app = Flask(__name__)
app.secret_key = "secret123"

# ================= DB =================
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="AbleConnect"
    )

# ================= ADMIN CHECK =================
def is_admin():
    return session.get("role") == "admin"

# ================= LOGIN =================
@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/home")
def home():
    if "user_id" not in session:
        return redirect("/")
    return render_template("index.html")

# ================= REGISTER =================
@app.route("/register", methods=["POST"])
def register():
    db = get_db()
    cursor = db.cursor()

    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    cursor.execute("""
        INSERT INTO Users (name, email, password_hash, status, role)
        VALUES (%s,%s,%s,'Active','user')
    """, (name, email, hashed))

    db.commit()
    cursor.close()
    db.close()

    return redirect("/")

# ================= LOGIN =================
@app.route("/login", methods=["POST"])
def login():
    db = get_db()
    cursor = db.cursor()

    email = request.form.get("email")
    password = request.form.get("password")

    cursor.execute("SELECT user_id, password_hash, role FROM Users WHERE email=%s", (email,))
    user = cursor.fetchone()

    cursor.close()
    db.close()

    if not user:
        return "User not found ❌"

    user_id, stored_hash, role = user

    if bcrypt.checkpw(password.encode(), stored_hash.encode()):
        session["user_id"] = user_id
        session["role"] = role
        return redirect("/home")
    else:
        return "Wrong password ❌"

# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ================= SERVICES =================
@app.route("/services")
def services():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT service_type_id, service_name FROM Service_Type")
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(data)

# ================= PROVIDERS =================
@app.route("/providers")
def providers():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT provider_id, name FROM Provider")
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(data)

# ================= BOOK =================
@app.route("/book", methods=["POST"])
def book():
    if "user_id" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()

    try:
        db.start_transaction()

        user_id = session.get("user_id")

        service_type_id = request.form.get("service_type_id")
        provider_id = request.form.get("provider_id")
        service_date = request.form.get("service_date")
        time_slot = request.form.get("time_slot")

        coupon = request.form.get("coupon")
        discount = 0

        if not service_type_id or not provider_id:
            return "Select all fields ❌"

        cursor.execute(
            "SELECT base_price FROM Service_Type WHERE service_type_id=%s",
            (service_type_id,)
        )
        price = cursor.fetchone()[0]

        # Coupon logic
        if coupon:
            cursor.execute("""
                SELECT discount_percent FROM Coupon
                WHERE code=%s AND expiry_date >= CURDATE()
            """, (coupon,))
            c = cursor.fetchone()
            if c:
                discount = c[0]

        total = price - (price * discount / 100)

        # 🔥 BLOCK SAME USER SAME SLOT
        cursor.execute("""
            SELECT COUNT(*) FROM Booking
            WHERE user_id=%s AND service_date=%s AND time_slot=%s
            AND status IN ('Pending','Confirmed')
        """, (user_id, service_date, time_slot))

        if cursor.fetchone()[0] > 0:
            db.rollback()
            return "You already booked this slot ❌"

        # INSERT
        cursor.execute("""
            INSERT INTO Booking
            (user_id, provider_id, service_type_id, total_amount, status, service_date, time_slot)
            VALUES (%s,%s,%s,%s,'Pending',%s,%s)
        """, (user_id, provider_id, service_type_id, total, service_date, time_slot))

        db.commit()
        return f"Booking Successful ✅ ₹{total}"

    except Exception as e:
        db.rollback()
        return f"{str(e)} ❌"

    finally:
        cursor.close()
        db.close()

# ================= DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT COUNT(*) FROM Users")
    users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Booking")
    bookings = cursor.fetchone()[0]

    cursor.execute("SELECT COALESCE(SUM(total_amount),0) FROM Booking")
    revenue = cursor.fetchone()[0]

    cursor.close()
    db.close()

    return jsonify({
        "users": users,
        "bookings": bookings,
        "revenue": revenue
    })

# ================= ADMIN =================
@app.route("/admin/users")
def admin_users():
    if not is_admin():
        return "Unauthorized ❌"
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT user_id, name, email FROM Users")
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(data)

@app.route("/admin/providers")
def admin_providers():
    if not is_admin():
        return "Unauthorized ❌"
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT provider_id, name, rating_avg FROM Provider")
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(data)

@app.route("/admin/bookings")
def admin_bookings():
    if not is_admin():
        return "Unauthorized ❌"
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        SELECT booking_id, user_id, provider_id, total_amount, status
        FROM Booking
    """)
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(data)

@app.route("/admin/update-booking/<int:id>/<status>")
def update_booking(id, status):
    if not is_admin():
        return "Unauthorized ❌"
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE Booking SET status=%s WHERE booking_id=%s",
        (status.strip(), id)
    )
    db.commit()
    cursor.close()
    db.close()
    return "OK"

@app.route("/admin/delete-user/<int:id>")
def delete_user(id):
    if not is_admin():
        return "Unauthorized ❌"
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Users WHERE user_id=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return "OK"

@app.route("/admin/delete-provider/<int:id>")
def delete_provider(id):
    if not is_admin():
        return "Unauthorized ❌"
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Provider WHERE provider_id=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return "OK"

# ================= FEEDBACK =================
@app.route("/feedback-page")
def feedback_page():
    if "user_id" not in session:
        return redirect("/")
    return render_template("feedback.html")

@app.route("/my-bookings")
def my_bookings():
    if "user_id" not in session:
        return jsonify([])

    db = get_db()
    cursor = db.cursor()

    user_id = session.get("user_id")

    cursor.execute("""
        SELECT booking_id 
        FROM Booking
        WHERE user_id = %s
        ORDER BY booking_id DESC
    """, (user_id,))

    data = cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify(data)

@app.route("/submit-feedback", methods=["POST"])
def submit_feedback():
    if "user_id" not in session:
        return redirect("/")

    db = get_db()
    cursor = db.cursor()

    user_id = session.get("user_id")
    booking_id = request.form.get("booking_id")
    rating = request.form.get("rating")
    comment = request.form.get("comment")

    if not rating:
        return "Please select a rating ❌"

    rating = int(rating)

    cursor.execute("""
        SELECT * FROM Booking 
        WHERE booking_id=%s AND user_id=%s
    """, (booking_id, user_id))

    if not cursor.fetchone():
        return "Invalid booking ❌"

    cursor.execute("""
        SELECT * FROM Feedback
        WHERE booking_id=%s AND user_id=%s
    """, (booking_id, user_id))

    if cursor.fetchone():
        return "Feedback already submitted ❌"

    cursor.execute("""
        INSERT INTO Feedback (user_id, booking_id, rating, comment)
        VALUES (%s,%s,%s,%s)
    """, (user_id, booking_id, rating, comment))

    db.commit()
    cursor.close()
    db.close()

    return "Feedback Submitted ✅"

# ================= PAGES =================
@app.route("/book-page")
def book_page():
    return render_template("book.html")

@app.route("/providers-page")
def providers_page():
    return render_template("providers.html")

@app.route("/dashboard-page")
def dashboard_page():
    return render_template("dashboard.html")

@app.route("/admin-page")
def admin_page():
    if not is_admin():
        return "Unauthorized ❌"
    return render_template("admin.html")

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)