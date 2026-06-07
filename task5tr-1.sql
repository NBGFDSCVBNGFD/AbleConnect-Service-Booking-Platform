DELIMITER //

CREATE TRIGGER after_booking_confirm
AFTER UPDATE ON Booking
FOR EACH ROW
BEGIN
    IF NEW.status = 'Confirmed' AND OLD.status != 'Confirmed' THEN
        UPDATE Revenue
        SET total_revenue = total_revenue + NEW.total_amount
        WHERE id = 1;
    END IF;
END //

DELIMITER ;