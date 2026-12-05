import os
import mysql.connector


def get_database_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "Siddesh@2006"),
        database=os.getenv("DB_NAME", "student_task_manager"),
    )
