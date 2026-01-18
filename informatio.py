import json
import os

# ---------------- STUDENT CLASS ----------------
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


# ---------------- STUDENT MANAGER CLASS ----------------
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                for s in data:
                    self.students.append(
                        Student(s["id"], s["name"], s["grade"])
                    )

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    def add_student(self, student_id, name, grade):
        for s in self.students:
            if s.student_id == student_id:
                print("❌ Student ID already exists!")
                return
        self.students.append(Student(student_id, name, grade))
        self.save_data()
        print("✅ Student added successfully")

    def update_student(self, student_id, name, grade):
        for s in self.students:
            if s.student_id == student_id:
                s.name = name
                s.grade = grade
                self.save_data()
                print("✅ Student updated successfully")
                return
        print("❌ Student not found")

    def delete_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_data()
                print("✅ Student deleted successfully")
                return
        print("❌ Student not found")

    def list_students(self):
        if not self.students:
            print("⚠ No students found")
            return
        print("\nID\tName\tGrade")
        print("-" * 25)
        for s in self.students:
            print(f"{s.student_id}\t{s.name}\t{s.grade}")


# ---------------- MAIN MENU ----------------
def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            manager.add_student(sid, name, grade)

        elif choice == "2":
            sid = input("Enter ID to update: ")
            name = input("Enter New Name: ")
            grade = input("Enter New Grade: ")
            manager.update_student(sid, name, grade)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("👋 Exiting program")
            break

        else:
            print("❌ Invalid choice")


# ---------------- RUN PROGRAM ----------------
if __name__ == "__main__":
    main()
