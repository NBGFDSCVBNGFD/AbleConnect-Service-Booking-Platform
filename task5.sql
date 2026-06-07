SELECT name, COUNT(booking_id) AS total_bookings
FROM Users
LEFT JOIN Booking
ON Users.user_id = Booking.user_id
GROUP BY Users.user_id;