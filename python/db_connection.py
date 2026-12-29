
import os
import mysql.connector


def create_connection():

    password = os.getenv("MYSQL_PASSWORD")

    if not password:
        raise ValueError("MYSQL_PASSWORD environment variable is missing.")

    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        user=os.getenv("MYSQL_USER", "root"),
        password=password,
        database=os.getenv("MYSQL_DATABASE", "ai_sql_analytics"),
        port=int(os.getenv("MYSQL_PORT", "3306"))
    )
