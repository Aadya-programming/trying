def attendencemanagmentsystem():
    print("welcome to attendence management system")
    print("1. add student")
    print("2. view student")
    print("3. mark attendence")
    print("4. view attendence")
    print("5. exit")
    choice = int(input("enter your choice: "))
    if choice == 1:
        addstudent()
    elif choice == 2:
        viewstudent()
    elif choice == 3:
        markattendence()
    elif choice == 4:
        viewattendence()
    elif choice == 5:
        exit()
    else:
        print("invalid choice")
def addstudent():
    name = input("enter student name: ")
    rollno = input("enter student roll no: ")
    with open("students.txt", "a") as f:
        f.write(name + "," + rollno + "\n")
    print("student added successfully")

def viewstudent():
    try:
        with open("students.txt", "r") as f:
            students = f.readlines()
            if not students:
                print("No students found.")
            else:
                print("Student List:")
                for student in students:
                    name, rollno = student.strip().split(",")
                    print(f"Name: {name}, Roll No: {rollno}")
    except FileNotFoundError:
        print("No students file found.")

def markattendence():
    print("markattendence function not implemented yet.")

def viewattendence():
    print("viewattendence function not implemented yet.")