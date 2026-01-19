CREATE DATABASE farming_ai;

USE farming_ai;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100),
    middle_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(150) UNIQUE,
    phone VARCHAR(20),
    dob DATE,
    age INT,
    location VARCHAR(200),
    state VARCHAR(200),
    land_size FLOAT,
    current_crop VARCHAR(200),
    password VARCHAR(255)
);

CREATE TABLE history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    disease VARCHAR(200),
    confidence FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

SELECT * FROM users;
SHOW TABLES;

