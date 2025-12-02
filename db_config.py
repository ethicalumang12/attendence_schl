import mysql.connector
from mysql.connector import Error


def connect_db():
    try:
        conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="umangsql12",
        database="attendance_db"
        )
        return conn
    except Error as e:
        print("Error connecting to MySQL:", e)
        return None