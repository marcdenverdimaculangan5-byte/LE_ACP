# Student class
class Student:
    def __init__(self, student_id, student_name, email, grades=None, courses=None):
        self.student_id = student_id
        self.student_name = student_name
        self.email = email
        self.grades = grades if grades is not None else {}
        self.courses = courses if courses is not None else set()

    def __str__(self):
        course_list = ', '.join(self.courses)
        grade_list = ', '.join(f"{course}: {grade}" for course, grade in self.grades.items())
        return (
            f"ID: {self.student_id}, Name: {self.student_name}, Email: {self.email}\n"
            f"Courses: [{course_list}]\n"
            f"Grades: [{grade_list}]\n"
            f"GPA: {self.calculate_gpa():.2f}"
        )

    def calculate_gpa(self):
        grade_map = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0}
        total_points = sum(grade_map.get(grade.upper(), 0.0) for grade in self.grades.values())
        count = len(self.grades)
        return total_points / count if count > 0 else 0.0


# StudentRecords class
class StudentRecords:
    def __init__(self):
        self.students = []

    def add_student(self, student_id, student_name, email, grades=None, courses=None):
        for student in self.students:
            if student.student_id == student_id:
                return "❌ Student ID already exists."
        new_student = Student(student_id, student_name, email, grades, courses)
        self.students.append(new_student)
        return "✅ Student added successfully."

    def update_student(self, student_id, email=None, grades=None, courses=None):
        for student in self.students:
            if student.student_id == student_id:
                if email:
                    student.email = email
                if grades:
                    student.grades.update(grades)
                if courses:
                    student.courses.update(courses)
                return "✅ Student updated successfully."
        return "❌ Student not found."

    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                return "✅ Student deleted successfully."
        return "❌ Student not found."

    def enroll_course(self, student_id, course):
        for student in self.students:
            if student.student_id == student_id:
                student.courses.add(course)
                return "✅ Course enrolled successfully."
        return "❌ Student not found."

    def search_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return str(student)
        return "❌ Student not found."

    def search_by_name(self, partial_name):
        results = []
        for student in self.students:
            if partial_name.lower() in student.student_name.lower():
                results.append(str(student))
        return "\n".join(results) if results else "❌ No matching students found."


# CLI Interface
def main():
    records = StudentRecords()

    while True:
        print("\nStudent Records Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Enroll Course")
        print("5. Search Student by ID")
        print("6. Search Students by Name")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            print("\nAdd New Student\n(Input the fields blank if you want to leave them empty).")
            sid = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            email = input("Enter Email: ")

            grades_input = input("Enter grades: (e.g. Math:A, English:B): ")
            grades = {}
            if grades_input:
                try:
                    for g in grades_input.split(","):
                        subject, grade = g.strip().split(":")
                        grades[subject.strip()] = grade.strip().upper()
                except:
                    print("⚠️ Invalid grade format.")

            courses_input = input("Enter courses: (e.g. Math, English): ")
            courses = set()
            if courses_input:
                courses = set(course.strip() for course in courses_input.split(","))

            print(records.add_student(sid, name, email, grades, courses))

        elif choice == "2":
            sid = input("Enter Student ID to update: ")
            email = input("New Email (leave blank to skip): ")

            grade_input = input("Update Grades? Format (subject:grade): ")
            grades = {}
            if grade_input:
                try:
                    for g in grade_input.split(","):
                        subject, grade = g.strip().split(":")
                        grades[subject.strip()] = grade.strip().upper()
                except:
                    print("⚠️ Invalid grade format.")
                    grades = None

            course_input = input("Add Courses? (comma-separated): ")
            courses = set()
            if course_input:
                courses = set(course.strip() for course in course_input.split(","))

            print(records.update_student(
                sid,
                email if email else None,
                grades if grades else None,
                courses if courses else None
            ))

        elif choice == "3":
            sid = input("Enter Student ID to delete: ")
            print(records.delete_student(sid))

        elif choice == "4":
            sid = input("Enter Student ID: ")
            course = input("Enter course name to enroll: ")
            print(records.enroll_course(sid, course))

        elif choice == "5":
            sid = input("Enter Student ID to search: ")
            print(records.search_by_id(sid))

        elif choice == "6":
            name = input("Enter name or part of the name to search: ")
            print(records.search_by_name(name))

        elif choice == "7":
            print("👋 Exiting Student Records System.")
            break

        else:
            print("❌ Invalid choice. Please enter 1-7.")


# Run the CLI
if __name__ == "__main__":
    main()