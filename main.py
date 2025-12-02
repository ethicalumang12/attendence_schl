from tkinter import Menu
from student import add_student, list_students, mark_attendance, view_attendance
while True:
    print('===== Attendance Management System =====')
    print('1. Add Student')
    print('2. List Students')
    print('3. Mark Attendance')
    print('4. View Attendance')
    print('5. Exit')


    choice = input('Enter choice (1-5): ').strip()


    if choice == '1':
        name = input('Enter student name: ')
        roll = input('Enter roll number: ')
        if add_student(name, roll):
            print('Student added successfully.')
        else:
            print('Failed to add student.')


    elif choice == '2':
        students = list_students()
        if not students:
            print('No students found.')
        else:
            print('ID | Name | Roll')
            for s in students:
                print(f"{s[0]} | {s[1]} | {s[2]}")


    elif choice == '3':
        roll = input('Enter roll number: ')
        status = input('Enter status (Present/Absent): ')
        status = status.capitalize()
        if status not in ('Present', 'Absent'):
            print('Status must be Present or Absent.')
        else:
            if mark_attendance(roll, status):
                print('Attendance marked.')
            else:
                print('Failed to mark attendance.')


    elif choice == '4':
        print('Optional: enter date range or leave blank for all records')
        sd = input('Start date (YYYY-MM-DD) or blank: ').strip() or None
        ed = input('End date (YYYY-MM-DD) or blank: ').strip() or None
        rows = view_attendance(sd, ed) if sd and ed else view_attendance()
        if not rows:
            print('No attendance records found.')
        else:
            print('ID | Roll | Date | Status')
            for r in rows:
                print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]}")


    elif choice == '5':
        print('Goodbye!')
        break
    else:
        print('Invalid choice. Try again.')


if __name__ == '__main__':
    Menu()