import os
from typing import Optional

import mysql.connector
from dotenv import load_dotenv


load_dotenv()


DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "CRUD python")


def connect_to_mysql() -> mysql.connector.MySQLConnection:
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
    )


def connect_to_database() -> mysql.connector.MySQLConnection:
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
    )


def initialize_database() -> None:
    connection = connect_to_mysql()
    cursor = connection.cursor()

    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS `" + DB_NAME.replace("`", "``") + "`"
    )
    cursor.execute("USE `" + DB_NAME.replace("`", "``") + "`")
    cursor.execute("SHOW TABLES LIKE 'users'")
    users_table_exists = cursor.fetchone() is not None
    cursor.execute("SHOW TABLES LIKE 'customers'")
    customers_table_exists = cursor.fetchone() is not None
    if users_table_exists and not customers_table_exists:
        cursor.execute("RENAME TABLE users TO customers")
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS customers (
            id INT AUTO_INCREMENT PRIMARY KEY,
            firstname VARCHAR(100) NOT NULL,
            lastname VARCHAR(100) NOT NULL,
            emailid VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL
        )
        """
    )

    cursor.close()
    connection.close()


def get_all_customers() -> list[dict]:
    connection = connect_to_database()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, firstname, lastname, emailid FROM customers ORDER BY id"
    )
    customers = cursor.fetchall()
    cursor.close()
    connection.close()
    return customers


def get_customer(customer_id: int) -> Optional[dict]:
    connection = connect_to_database()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT id, firstname, lastname, emailid FROM customers WHERE id = %s",
        (customer_id,),
    )
    customer = cursor.fetchone()
    cursor.close()
    connection.close()
    return customer


def create_customer(
    firstname: str,
    lastname: str,
    emailid: str,
    password: str,
) -> dict:
    if not firstname or not lastname or not password:
        raise ValueError("Firstname, lastname and password are required")

    connection = connect_to_database()
    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO customers (firstname, lastname, emailid, password)
            VALUES (%s, %s, %s, %s)
            """,
            (firstname, lastname, emailid, password),
        )
        connection.commit()
        customer_id = cursor.lastrowid
    except mysql.connector.IntegrityError as error:
        connection.rollback()
        raise ValueError("Email address already exists") from error
    finally:
        cursor.close()
        connection.close()

    return get_customer(customer_id)


def update_customer(
    customer_id: int,
    firstname: Optional[str] = None,
    lastname: Optional[str] = None,
    emailid: Optional[str] = None,
    password: Optional[str] = None,
) -> Optional[dict]:
    fields = []
    values = []

    if firstname is not None:
        fields.append("firstname = %s")
        values.append(firstname)
    if lastname is not None:
        fields.append("lastname = %s")
        values.append(lastname)
    if emailid is not None:
        fields.append("emailid = %s")
        values.append(emailid)
    if password is not None:
        fields.append("password = %s")
        values.append(password)

    if not fields:
        return get_customer(customer_id)

    connection = connect_to_database()
    cursor = connection.cursor()
    try:
        sql = "UPDATE customers SET " + ", ".join(fields) + " WHERE id = %s"
        cursor.execute(sql, (*values, customer_id))
        connection.commit()
        if cursor.rowcount == 0:
            return None
    except mysql.connector.IntegrityError as error:
        connection.rollback()
        raise ValueError("Email address already exists") from error
    finally:
        cursor.close()
        connection.close()

    return get_customer(customer_id)


def delete_customer(customer_id: int) -> bool:
    connection = connect_to_database()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM customers WHERE id = %s", (customer_id,))
    connection.commit()
    deleted = cursor.rowcount > 0
    cursor.close()
    connection.close()
    return deleted
