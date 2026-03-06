print("Welcome to Student Management System !!!")

Student_list = []

class Student_System:

    
    def add_student(self, name, marks):
        Student_list.append({"name": name, "marks": marks})
        print("Student added successfully!")

    
    def display(self):
        if len(Student_list) == 0:
            print("No student records found.")
        else:
            print("Student Records:")
            for student in Student_list:
                print("Name:", student["name"], "Marks:", student["marks"])
            print()

    
    def update(self, name, new_marks):
        for student in Student_list:
            if student["name"] == name:
                student["marks"] = new_marks
                print("Marks updated successfully!\n")
                return
        print("Student not found.")

    
    def delete(self, name):
        for student in Student_list:
            if student["name"] == name:
                Student_list.remove(student)
                print("Student deleted successfully!")
                return
        print("Student not found.")

    



c = Student_System()

while True:
    print("1.Add Student")
    print("2.Display Students")
    print("3.Update Marks")
    print("4.Delete Student")
    print("6.Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        c.add_student(name, marks)

    elif ch == 2:
        c.display()

    elif ch == 3:
        name = input("Enter student name to update: ")
        new_marks = int(input("Enter new marks: "))
        c.update(name, new_marks)

    elif ch == 4:
        name = input("Enter student name to delete: ")
        c.delete(name)

    elif ch == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!\n")