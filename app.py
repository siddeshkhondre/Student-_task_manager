from flask import Flask, render_template, request,redirect,session

from db_config import get_database_connection

app=Flask(__name__)

app.secret_key='Students_task_manager'

@app.before_request
def check_login():
    if request.endpoint not in ('login', 'logout', 'static') and 'user_id' not in session:
        return redirect('/login/')

# login page
@app.route('/login/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        connection = get_database_connection()

        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()
        
        connection.close()

        # Check credentials
        if user:
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            return redirect('/')
        else:
            error_message = 'Invalid username or password'
            return render_template('login.html', error_message=error_message)

    return render_template(
        'login.html',
        error_message=None
    )

# logout route
@app.route('/logout/')
def logout():
    session.clear()
    return redirect('/login/')



@app.route('/')
def home():
 # Create database connection
 connection = get_database_connection()
 
 # Create cursor object
 cursor = connection.cursor()
 
 # -----------------------------
 # Total Students
 # -----------------------------
 
 cursor.execute(
     "SELECT COUNT(*) FROM students"
 )
 
 total_students = cursor.fetchone()[0]
 
 
 
 # -----------------------------
 # Total Tasks
 # -----------------------------
 
 cursor.execute(
     "SELECT COUNT(*) FROM task"
 )
 
 total_tasks = cursor.fetchone()[0]
 
 
 
 # -----------------------------
 # Total Attendance Records
 # -----------------------------
 
 cursor.execute(
     "SELECT COUNT(*) FROM attendance"
 )
 
 total_attendance = cursor.fetchone()[0]
 
 
 
 # -----------------------------
 # Total Task Assignments
 # -----------------------------
 
 cursor.execute(
     "SELECT COUNT(*) FROM student_task"
 )
 
 total_assignments = cursor.fetchone()[0]
 
 
 
 # Close database connection
 cursor.close()
 connection.close()
 
 # Load dashboard page
 return render_template(
     'index.html',
     total_students=total_students,
     total_tasks=total_tasks,
     total_attendance=total_attendance,
     total_assignments=total_assignments
 )

#Add Student Page     
@app.route('/add_student/', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']
        admission_date = request.form['admission_date']

        connection = get_database_connection()
        cursor = connection.cursor()
        query = "INSERT INTO students (first_name, last_name, gender, mobile_number, email, course_name, admission_date) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        cursor.execute(query, (first_name, last_name, gender, mobile_number, email, course_name, admission_date))
        connection.commit()
        cursor.close()
        connection.close()
        return redirect('/students')

    return render_template('add_student.html')

#All Students Page
@app.route('/students/')
def students():
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    student_list = cursor.fetchall()
    cursor.close()
    connection.close()
    return render_template('students.html', students=student_list)
#Edit Student Page
@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    #create db connection
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    #check form submission
    if request.method == 'POST':

        #get form data
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']



        #Sql Update Query

        query = "UPDATE students SET first_name=%s, last_name=%s, gender=%s, mobile_number=%s, email=%s, course_name=%s WHERE student_id=%s"

        #execute query
        cursor.execute(query, (first_name, last_name, gender, mobile_number, email, course_name, student_id))

        #Save changes
        connection.commit()

        #close connection
        cursor.close()

        connection.close()

        return redirect('/students')

    #Fetch existing student data
    query = "SELECT * FROM students WHERE student_id=%s"

    #execute query
    cursor.execute(query, (student_id,))

    #fetch single student record
    student = cursor.fetchone()

    #close connection
    cursor.close()
    connection.close()

    #load edit page
    return render_template('edit_student.html', student=student)

#Delete student
@app.route('/delete_student/<int:student_id>', methods=['POST'])
def delete_student(student_id):

    #Create database connection
    connection = get_database_connection()

    # Create cursor object
    cursor = connection.cursor()

    # SQL delete query
    query = """
        DELETE FROM students
        WHERE student_id = %s
    """

    # Execute query
    cursor.execute(query, (student_id,))


    # Save changes
    connection.commit()

    #close database connection
    cursor.close()
    connection.close()

    # Redirect to student list page
    return redirect('/students')

# Attendance Page
@app.route('/attendance/', methods= ['GET','POST'])
def attendance():

    # Create database connection
    connection = get_database_connection()

    #Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Save attendance details from the attendance form
    if request.method == 'POST':

        #Get from data
        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remarks = request.form.get('remarks','')

        # SQL insert query
        query ="""
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES
            (%s, %s, %s, %s)
        """

        # Execute query
        cursor.execute(
            query,
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
        )

        # save changes
        connection.commit()

        cursor.close()
        connection.close()

        # redirect to attendance report page
        return redirect('/attendance_report/')

    # Fetch all students
    query = """
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """

    cursor.execute(query)

    # Fetch students
    student_list = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()


    # Load Page
    return render_template(
        'attendance.html',
        students=student_list
    )

# Attendance report page
@app.route('/attendance_report/')
def attendance_report():

    # Create database connection
    connection =get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL query with INNER JOIN 
    query = """
            SELECT 

            attendance.attendance_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,

            students.first_name,
            students.last_name,
            students.course_name

        FROM attendance

        INNER JOIN students
            ON attendance.student_id = students.student_id

        ORDER BY attendance.attendance_id DESC    
    """

    # Execute query
    cursor.execute(query)

    # Fetch records
    attendance_list = cursor.fetchall()

    #Close connection 
    cursor.close()

    connection.close()

    # Page Load
    return render_template(
        'attendance_report.html',
        attendance_record=attendance_list
    )

# add task page
@app.route('/add_task/', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        task_name = request.form['task_name'].strip()
        due_date = request.form['due_date']
        task_description = request.form.get('task_description', '').strip()
        task_maximum_mark = request.form['task_maximum_mark']

        connection = get_database_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO task (task_name, due_date, task_description, maximum_mark, task_maximum_mark) VALUES (%s, %s, %s, %s, %s)",
                (task_name, due_date, task_description, task_maximum_mark, task_maximum_mark)
            )
            connection.commit()
        finally:
            cursor.close()
            connection.close()
        return redirect('/tasks/')

    return render_template('add_task.html')
# Task List Page
@app.route('/tasks/')
def task():
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM task ORDER BY task_id ASC"
     )
    task_list = cursor.fetchall()
    cursor.close()
    connection.close()
    return render_template('tasks.html', tasks=task_list)



# assign task to student
@app.route('/assign_task/',methods=['GET','POST'])
def assign_task():

    # create database connection
    connection = get_database_connection()

    #cursor object
    cursor = connection.cursor(dictionary=True)

    # save assignment 
    if request.method == 'POST' :

        # get from data
        student_id = request.form['student_id']
        task_id = request.form.get('task_id')
        submission_status= request.form['submission_status']
        marks_obtained = request.form.get('marks_obtained') or None
        remarks = request.form['remarks']

        # SQL INSERT query
        query = """
            INSERT INTO student_task
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                submission_date,
                remarks
            )
            VALUES
            (%s, %s, %s, %s, CURDATE(), %s)
        """

        cursor.execute(
            query,
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
            )
        )

        #save changes
        connection.commit()

        cursor.close()
        connection.close()

        #Redirect page to the student tasks report page
        return redirect('/student_tasks/')

    # Fetch student list
    cursor.execute("""
        SELECT * from students
        ORDER BY first_name ASC
    """)

    student_list = cursor.fetchall()

    # fetch tasks list
    cursor.execute("""
        SELECT * FROM  task
        ORDER BY task_name ASC
    """)

    task_list = cursor.fetchall()

    # close connection
    cursor.close()

    connection.close()

    # load page
    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )

# Student Tasks Report Page
@app.route('/student_tasks/')
def student_tasks():


    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    # SQL query with multiple joins
    query = """
        SELECT

            student_task.student_task_id,
            student_task.submission_status,
            student_task.marks_obtained,
            student_task.submission_date,
            student_task.remarks,

            students.first_name,
            students.last_name,

            task.task_name,
            task.task_maximum_mark

        FROM student_task

        INNER JOIN students
            ON student_task.student_id = students.student_id

        INNER JOIN task
            ON student_task.task_id = task.task_id

        ORDER BY student_task.student_task_id DESC            
    """

    # Execute query
    cursor.execute(query)

    # Fetch assignment records
    task_records = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()

    # Load page
    return render_template(
        'student_tasks.html',
        task_records=task_records
    )



# Attendance summary page
@app.route('/attendance_summary/')
def attendance_summary():

    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    # SQL query for attendance summary
    query = """
    SELECT
        attendance_date,
        COUNT(attendance_id) AS total_records,
        SUM(CASE
            WHEN attendance_status = 'Present' THEN 1
            ELSE 0
        END) AS total_present,
        SUM(CASE
            WHEN attendance_status = 'Absent' THEN 1
            ELSE 0
        END) AS total_absent,
        SUM(CASE
            WHEN attendance_status = 'Leave' THEN 1
            ELSE 0
        END) AS total_leave
    FROM attendance
    GROUP BY attendance_date
    ORDER BY attendance_date DESC
    """

    cursor.execute(query)
    attendance_summary_records = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()

    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
    )

@app.route('/performance_report/')
def performance_report():

    connection = get_database_connection()

    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name,

            COUNT(student_task.student_task_id) AS total_tasks,

            SUM(student_task.marks_obtained) AS total_marks,

            AVG(student_task.marks_obtained) AS average_marks,

            SUM(
                CASE 
                    WHEN student_task.submission_status = 'Submitted' 
                    THEN 1 
                    ELSE 0 
                END
            ) AS total_tasks_submitted,

            SUM(
                CASE 
                    WHEN student_task.submission_status = 'Not Submitted' 
                    THEN 1 
                    ELSE 0 
                END
            ) AS total_tasks_not_submitted,

            AVG(student_task.marks_obtained) AS average_marks_obtained

        FROM students
        LEFT JOIN student_task
            ON students.student_id = student_task.student_id
        GROUP BY
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name
        ORDER BY students.first_name ASC
    """

    cursor.execute(query)
    performance_records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )

# navbar page
@app.route('/navbar/')
def navbar():
    return render_template('navbar.html')

if __name__=='__main__':
    app.run(debug=True)

    
    
    
    
    



