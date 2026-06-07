USE AbleConnect;

-- =========================
-- Transaction Example
-- =========================

START TRANSACTION;

INSERT INTO Booking
(user_id, provider_id, service_type_id, coupon_id,
service_date, time_slot, pickup_location, drop_location,
total_amount, status)

VALUES
(1,1,1,1,'2026-03-25','11AM-12PM','Home','Clinic',450,'Pending');

UPDATE Provider
SET verified_status = TRUE
WHERE provider_id = 1;

COMMIT;


-- =========================
-- Rollback Example
-- =========================

START TRANSACTION;

UPDATE Provider
SET rating_avg = 4.9
WHERE provider_id = 1;

ROLLBACK;


-- =========================
-- Conflicting Transactions
-- =========================

-- Transaction 1
START TRANSACTION;
UPDATE Provider
SET rating_avg = 4.8
WHERE provider_id = 1;

-- (Do not commit yet)


-- Transaction 2 (run in another session)
START TRANSACTION;
UPDATE Provider
SET rating_avg = 3.5
WHERE provider_id = 1;

-- Commit transactions
COMMIT;
