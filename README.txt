Student Task Manager - setup

1. Install packages: python -m pip install -r requirements.txt
2. Create/update the project database by running sql/database.sql in MySQL.
   The database name used by this project is student_task_manager.
3. Set DB_PASSWORD to the password for your local MySQL account. In PowerShell:
   $env:DB_PASSWORD = 'your-password'
4. Start the app: python app.py
5. Open http://127.0.0.1:5000

The task and student_task table names are singular, matching the SQL setup.
