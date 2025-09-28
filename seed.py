#!/usr/bin/python3
"""
Seed script for setting up ALX_prodev database and user_data table.
"""
import mysql.connector
import csv
import uuid


def connect_db():
    """Connect to MySQL server (not specific to database)."""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root"  # adjust if needed
        )
        return connection
    except mysql.connector.Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None


def create_database(connection):
    """Create ALX_prodev database if it does not exist."""
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS ALX_prodev")
    cursor.close()


def connect_to_prodev():
    """Connect directly to ALX_prodev database."""
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="ALX_prodev"
        )
        return connection
    except mysql.connector.Error as e:
        print(f"Error connecting to ALX_prodev: {e}")
        return None


def create_table(connection):
    """Create user_data table if not exists."""
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_data (
            user_id CHAR(36) PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            age DECIMAL NOT NULL,
            INDEX (user_id)
        )
    """)
    connection.commit()
    print("Table user_data created successfully")
    cursor.close()


def insert_data(connection, csv_file):
    """Insert data from CSV into table if not already present."""
    cursor = connection.cursor()
    with open(csv_file, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            uid = str(uuid.uuid4())
            cursor.execute(
                "INSERT IGNORE INTO user_data (user_id, name, email, age) "
                "VALUES (%s, %s, %s, %s)",
                (uid, row['name'], row['email'], row['age'])
            )
    connection.commit()
    cursor.close()
