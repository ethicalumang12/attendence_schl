from db_config import connect_db

def mark_attendance(cursor, db):
    print("--- Mark Attendance ---")
    roll = input("Enter Roll Number: ")
    db = connect_db()
    cursor=db.cursor()

    try:
        cursor.execute("SELECT id FROM students WHERE roll = %s", (roll,))
        result = cursor.fetchone()
        if result is None:
            print("No student found with this Roll Number!")
            return
        student_id = result[0]
    except Exception as e:
        print("Error fetching student:", e)
        return


    status = input("Enter status (Present/Absent): ").strip().capitalize()
    if status not in ["Present", "Absent"]:
        print("Invalid status! Please enter 'Present' or 'Absent'.")
        return


    try:
        cursor.execute(
        "INSERT INTO attendance (id, status, date) VALUES (%s, %s, CURDATE())",
        (student_id, status))
        db.commit()
        print("Attendance marked successfully!")
    except Exception as e:
        print("Error marking attendance:", e)
        print("Failed to mark attendance.")



def view_attendance(start_date=None, end_date=None):
    db = connect_db()
    if not db:
        return []
    cursor = db.cursor()
    try:
        query = "SELECT id, roll, date, status FROM attendance"
        params = []
        if start_date and end_date:
            query += " WHERE date BETWEEN %s AND %s"
            params = [start_date, end_date]
            query += " ORDER BY date DESC"
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return rows
    except Exception as e:
        print("Error fetching attendance:", e)
        return []
    finally:
        cursor.close()
        db.close()


def add_student(name, roll):
    db = connect_db()
    if not db:
        return False
    cursor = db.cursor()
    try:
        cursor.execute("INSERT INTO students (name, roll) VALUES (%s, %s)", (name, roll))
        db.commit()
        return True
    except Exception as e:
        print("Error while adding student:", e)
        return False
    finally:
        cursor.close()
        db.close()




def list_students():
    db = connect_db()
    if not db:
        return []
    cursor = db.cursor()
    try:
        cursor.execute("SELECT id, name, roll FROM students ORDER BY roll")
        rows = cursor.fetchall()
        return rows
    except Exception as e:
        print("Error fetching students:", e)
        return []
    finally:
        cursor.close()
        db.close()