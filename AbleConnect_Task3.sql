
CREATE DATABASE IF NOT EXISTS AbleConnect;
USE AbleConnect;

-- ADMIN TABLE
CREATE TABLE Admin (
    admin_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255),
    role VARCHAR(50)
);

-- USERS TABLE
CREATE TABLE Users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(15),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20),
    managed_by INT,
    FOREIGN KEY (managed_by) REFERENCES Admin(admin_id)
);

-- PROVIDER TABLE
CREATE TABLE Provider (
    provider_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    phone VARCHAR(15),
    email VARCHAR(100),
    service_area VARCHAR(100),
    rating_avg DECIMAL(2,1),
    verified_status BOOLEAN DEFAULT FALSE
);

-- SERVICE TYPE
CREATE TABLE Service_Type (
    service_type_id INT PRIMARY KEY AUTO_INCREMENT,
    service_name VARCHAR(100),
    base_price DECIMAL(8,2),
    eligibility_rule TEXT,
    duration INT
);

-- COUPON
CREATE TABLE Coupon (
    coupon_id INT PRIMARY KEY AUTO_INCREMENT,
    code VARCHAR(50) UNIQUE,
    discount_percent INT,
    expiry_date DATE,
    min_value DECIMAL(8,2)
);

-- BOOKING
CREATE TABLE Booking (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    provider_id INT,
    service_type_id INT,
    coupon_id INT,
    requested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    service_date DATE,
    time_slot VARCHAR(50),
    pickup_location TEXT,
    drop_location TEXT,
    total_amount DECIMAL(8,2),
    status VARCHAR(30),
    FOREIGN KEY (user_id) REFERENCES Users(user_id),
    FOREIGN KEY (provider_id) REFERENCES Provider(provider_id),
    FOREIGN KEY (service_type_id) REFERENCES Service_Type(service_type_id),
    FOREIGN KEY (coupon_id) REFERENCES Coupon(coupon_id)
);

-- FEEDBACK
CREATE TABLE Feedback (
    feedback_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT UNIQUE,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    review_text TEXT,
    given_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES Booking(booking_id)
);

-- BENEFICIARY
CREATE TABLE Beneficiary (
    beneficiary_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    relation_to_user VARCHAR(50),
    FOREIGN KEY (booking_id) REFERENCES Booking(booking_id)
);
-- NEW FEATURES (ADD AT END)

ALTER TABLE Users 
ADD is_pwd BOOLEAN DEFAULT FALSE;

ALTER TABLE Provider 
ADD availability BOOLEAN DEFAULT TRUE;

-- Sample update
UPDATE Users SET is_pwd = TRUE WHERE user_id = 1;

-- INDEXES
CREATE INDEX idx_booking_user ON Booking(user_id);
CREATE INDEX idx_booking_provider ON Booking(provider_id);
CREATE INDEX idx_booking_service ON Booking(service_type_id);
CREATE INDEX idx_coupon_code ON Coupon(code);

-- SAMPLE DATA
INSERT INTO Admin (name,email,password_hash,role)
VALUES ('Admin One','admin@mail.com','hash','SuperAdmin');

INSERT INTO Users (name,email,phone,status,managed_by)
VALUES ('Aman','aman@mail.com','9999999999','Active',1),
       ('Riya','riya@mail.com','8888888888','Active',1);

INSERT INTO Provider (name,phone,email,service_area,rating_avg,verified_status)
VALUES ('Care Helper','7777777777','prov@mail.com','Delhi',4.5,TRUE);

INSERT INTO Service_Type (service_name,base_price,eligibility_rule,duration)
VALUES ('Physiotherapy',500.00,'Senior Citizens',60);

INSERT INTO Coupon (code,discount_percent,expiry_date,min_value)
VALUES ('NEW10',10,'2026-12-31',300.00);

INSERT INTO Booking (user_id,provider_id,service_type_id,coupon_id,service_date,time_slot,pickup_location,drop_location,total_amount,status)
VALUES (1,1,1,1,'2026-03-10','10AM-11AM','Home','Clinic',450.00,'Confirmed');

INSERT INTO Feedback (booking_id,rating,review_text)
VALUES (1,5,'Excellent service');

INSERT INTO Beneficiary (booking_id,name,age,gender,relation_to_user)
VALUES (1,'Rahul',65,'Male','Father');
-- ===== ADVANCED FEATURES =====

ALTER TABLE Users ADD is_pwd BOOLEAN DEFAULT FALSE;

ALTER TABLE Provider ADD available_slots INT DEFAULT 5;

-- Sample update
UPDATE Users SET is_pwd = TRUE WHERE user_id = 1;
