from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Abstract method enforces that any child class MUST implement this method
    @abstractmethod
    def display_info(self):
        pass

class Student(Person):
    school_name = "Tech Academy"

    def __init__(self, name, age, student_id, course):
        super().__init__(name, age) 
        
        self.__student_id = student_id 
        
        self.course = course

    def get_student_id(self):
        return self.__student_id

    def display_info(self):
        print(f"ID: {self.__student_id} | Name: {self.name} | Age: {self.age} | Course: {self.course}")

    def update_info(self, name, age, course):
        if name: self.name = name
        if age: self.age = age
        if course: self.course = course


class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self):
        print("\n--- Add Student ---")
        student_id = input("Enter Student ID: ")
        
        if student_id in self.students:
            print("Error: Student ID already exists.")
            return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        
        new_student = Student(name, age, student_id, course)
        self.students[student_id] = new_student
        print(f"Success: {name} enrolled in {Student.school_name}.")

    def view_students(self):
        print("\n--- Student Records ---")
        if not self.students:
            print("No records found.")
        else:
            for student in self.students.values():
                student.display_info()

    def update_student(self):
        print("\n--- Update Record ---")
        student_id = input("Enter the ID of the student to update: ")
        
        if student_id in self.students:
            student = self.students[student_id]
            print("Leave blank and press Enter to keep current value.")
            
            new_name = input(f"New Name ({student.name}): ")
            new_age_input = input(f"New Age ({student.age}): ")
            new_course = input(f"New Course ({student.course}): ")
            
            new_age = int(new_age_input) if new_age_input.isdigit() else None
            
            student.update_info(new_name, new_age, new_course)
            print("Success: Record updated.")
        else:
            print("Error: Student not found.")

    def delete_student(self):
        print("\n--- Delete Record ---")
        student_id = input("Enter Student ID to delete: ")
        
        if student_id in self.students:
            name = self.students[student_id].name
            del self.students[student_id]
            print(f"Success: Record for {name} deleted.")
        else:
            print("Error: Student not found.")


def main():
    manager = StudentManager()
    
    while True:
        print("\n=== Student Management System ===")
        print("1. Add new student")
        print("2. View student details")
        print("3. Update student records")
        print("4. Delete student records")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            manager.add_student()
        elif choice == '2':
            manager.view_students()
        elif choice == '3':
            manager.update_student()
        elif choice == '4':
            manager.delete_student()
        elif choice == '5':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()