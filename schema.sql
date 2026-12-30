CREATE DATABASE IF NOT EXISTS `CRUD python`;

USE `CRUD python`;

-- Existing projects: rename the old table before running this script.
-- RENAME TABLE users TO customers;

CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    firstname VARCHAR(100) NOT NULL,
    lastname VARCHAR(100) NOT NULL,
    emailid VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);
