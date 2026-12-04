import os
import mysql.connector


def get_database_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "gateway01.ap-southeast-1.prod.aws.tidbcloud.com"),
        user=os.getenv("DB_USER", "HUkQAGVQdmejReh.root"),
        password=os.getenv("DB_PASSWORD", "NdAZuUM3TBMqpvCq"),
        database=os.getenv("DB_NAME", "student_task_manager"),
        port = 4000
    )
