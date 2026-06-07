USE ableconnect;

-- 1. Retrieve all users
SELECT * FROM users;

-- 2. Retrieve all PwD users
SELECT * 
FROM users
WHERE is_pwd = 1;

-- 3. Retrieve non-PwD users
SELECT * 
FROM users
WHERE is_pwd = 0;

-- 4. Display only names and emails of users (Projection)
SELECT full_name, email 
FROM users;

-- 5. Count total number of users (Aggregation)
SELECT COUNT(*) AS total_users
FROM users;

-- 6. Count number of PwD users
SELECT COUNT(*) AS total_pwd_users
FROM users
WHERE is_pwd = 1;

-- 7. Retrieve users from a specific city
SELECT * 
FROM users
WHERE city = 'Delhi';

-- 8. Retrieve all admin records
SELECT * FROM admin;

-- 9. Retrieve admin names and roles
SELECT name, role 
FROM admin;

-- 10. Count total admins
SELECT COUNT(*) AS total_admins
FROM admin;

-- 11. Retrieve all messages
SELECT * FROM messages;

-- 12. Retrieve messages sent by a specific user
SELECT * 
FROM messages
WHERE sender_id = 1;

-- 13. Retrieve messages received by a specific user
SELECT * 
FROM messages
WHERE receiver_id = 1;

-- 14. Join users with messages (Sender Name with Message)
SELECT u.full_name, m.message_text, m.sent_at
FROM users u
JOIN messages m 
ON u.user_id = m.sender_id;

-- 15. Join users with received messages (Receiver Name)
SELECT u.full_name, m.message_text
FROM users u
JOIN messages m
ON u.user_id = m.receiver_id;

--16 DELETE 
CREATE TABLE users (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);
CREATE TABLE companies (
    id INT PRIMARY KEY,
    company_name VARCHAR(100),
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
    ON DELETE CASCADE
);
INSERT INTO users VALUES (1,'Parth');

INSERT INTO companies VALUES (1,'Google',1);
SELECT * FROM companies;
DELETE FROM users WHERE id = 1;
SELECT * FROM companies;


CREATE TABLE USER (
    User_ID INT PRIMARY KEY,
    Name VARCHAR(100),
    Email VARCHAR(100) UNIQUE,
    Phone VARCHAR(15),
    City VARCHAR(50),
    Created_At DATETIME,
    Status VARCHAR(20)
);
DELETE FROM USER
WHERE User_ID = 1;

FOREIGN KEY (User_ID) REFERENCES USER(User_ID)
ON DELETE CASCADE

DELETE FROM USER
WHERE User_ID = 1;
INSERT INTO USER VALUES
(1,'Parth','parth@gmail.com','9999999999','Delhi',NOW(),'Active');
DELETE FROM USER WHERE User_ID = 1;
DELETE FROM `USER`
WHERE User_ID = 1;
//group by
SELECT U.Name, COUNT(C.Company_ID) AS Total_Companies
FROM USER U
JOIN Companies C
ON U.User_ID = C.User_ID
GROUP BY U.Name;

CREATE TABLE companies (
    Company_ID INT PRIMARY KEY,
    Company_Name VARCHAR(100),
    User_ID INT,
    FOREIGN KEY (User_ID) REFERENCES users(User_ID)
    ON DELETE CASCADE
);


INSERT INTO users VALUES
(1,'Parth','parth@gmail.com','9999999999','Delhi',NOW(),'Active'),
(2,'Rahul','rahul@gmail.com','8888888888','Mumbai',NOW(),'Active');

INSERT INTO companies VALUES
(1,'Google',1),
(2,'Microsoft',1),
(3,'Amazon',2);

SELECT u.user_id, u.Name, COUNT(b.Booking_ID)
FROM Users u
JOIN Booking b ON u.user_id = b.user_id
GROUP BY u.user_id, u.Name
HAVING COUNT(b.Booking_ID) > (
    SELECT AVG(cnt)
    FROM (
        SELECT COUNT(*) AS cnt
        FROM Booking
        GROUP BY user_id
    ) AS temp
);
SELECT u.user_id, SUM(b.Total_Amount) AS total_spent
FROM Users u
JOIN Booking b ON u.user_id = b.user_id
GROUP BY u.user_id
HAVING SUM(b.Total_Amount) > (
    SELECT AVG(total_spent)
    FROM (
        SELECT SUM(Total_Amount) AS total_spent
        FROM Booking
        GROUP BY user_id
    ) AS temp
);
SELECT p.worker_id
FROM worker p
WHERE NOT EXISTS (
    SELECT s.service_type_id
    FROM Service_Type s
    WHERE NOT EXISTS (
        SELECT 1
        FROM Booking b
        WHERE b.provider_id = p.worker_id
        AND b.service_type_id = s.service_type_id
    )
);