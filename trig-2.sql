    USE AbleConnect;

    DROP TRIGGER IF EXISTS prevent_invalid_booking;

    DELIMITER //

    CREATE TRIGGER prevent_invalid_booking
    BEFORE INSERT ON Booking
    FOR EACH ROW
    BEGIN
        IF NEW.total_amount <= 0 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Invalid booking amount';
        END IF;
    END //

    DELIMITER ;
    INSERT INTO Booking
    (user_id, provider_id, service_type_id,
    service_date, time_slot, pickup_location,
    drop_location, total_amount, status)
    VALUES
    (1,1,1,'2026-03-25','10AM-11AM','Home','Clinic',0,'Pending');
    INSERT INTO Booking
    (user_id, provider_id, service_type_id,
    service_date, time_slot, pickup_location,
    drop_location, total_amount, status)
    VALUES
    (1,1,1,'2026-03-25','10AM-11AM','Home','Clinic',450,'Pending');