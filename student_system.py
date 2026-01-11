# Create an app that handles students' grades

import re # Importing the regular expressions module for input validation (Part 6)

# Part 1: Define the Student class
class Student:
    """
    A class representing a student with a name, email, and grades.
    """
    def __init__(self, name, email, grades=None):
        # Attributes
        self.name = name
        self.email = email
        # If no grades are provided, initialize with an empty list
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        # Adds a grade to the student's list of grades.
        self.grades.append(grade)

    def average_grade(self):
        #Calculates and returns the average grade of the student.
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        # Prints the student details.
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average: {self.average_grade():.2f}")
        print("-" * 30)

    # Part 4: Tuple Practice (Method inside class)
    def grades_tuple(self):
        # Returns the grades list converted to a tuple.
        return tuple(self.grades)
    
# Part 2: Working with Objects
print("=== Part 2: Object Creation & Manipulation ===\n")

# Create 3 student objects
student1 = Student("Isabel Johnson", "jisabel@example.com", [87, 91, 79])
student2 = Student("Marc Smith", "marc.smith@work.org", [84, 77, 93])
student3 = Student("Britany Brown", "bbrown@school.net", [77, 65, 80])

# Add 2 new grades to each student
student1.add_grade(95); student1.add_grade(88)
student2.add_grade(81); student2.add_grade(99)
student3.add_grade(89); student3.add_grade(85)

# Display info
student1.display_info()
student2.display_info()
student3.display_info()

# Part 3: Dictionary & Set Integration
print("\n=== Part 3: Dictionaries & Sets ===\n")

# Create dictionary mapping email -> Student object
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

def get_student_by_email(email):
    # Retrieves a student object safely using .get().
    student = student_dict.get(email)
    if student:
        print(f"Found student: {student.name}")
    else:
        print(f"No student found with email: {email}")

# Test the function
get_student_by_email("jisabel@example.com")
get_student_by_email("fake@email.com")

# Create a set of all unique grades across all students
all_grades = student1.grades + student2.grades + student3.grades
unique_grades = set(all_grades)
print(f"Unique grades across all students: {unique_grades}")


# Part 4: Tuple Practice
print("\n=== Part 4: Tuple Practice ===\n")

# Get grades as a tuple for student 1
s1_grades_tuple = student1.grades_tuple()
print(f"Tuple of grades: {s1_grades_tuple}")

# Demonstrate immutability
try:
    s1_grades_tuple[0] = 100  # This triggers an error because tuples cannot change
except TypeError as e:
    print(f"Error caught: {e}")
    print("Explanation: You cannot modify a tuple after it is created.")


# Part 5: List Operations
print("\n=== Part 5: List Operations ===\n")

students_list = [student1, student2, student3]

for student in students_list:
    # Remove last grade
    removed = student.grades.pop()
    print(f"Removed last grade ({removed}) for {student.name}")
    
    # Access first and last (new last)
    print(f"  First grade: {student.grades[0]}")
    print(f"  Last grade: {student.grades[-1]}")
    
    # Print number of grades
    print(f"  Total grades count: {len(student.grades)}")


# Part 6: Regular Expressions
print("\n=== Part 6: Bonus (Regex & Logic) ===\n")

# Validate emails using Regex
# Pattern: chars@chars.chars
email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

for student in students_list:
    if re.match(email_pattern, student.email):
        print(f"Email '{student.email}' is valid.")
    else:
        print(f"Email '{student.email}' is INVALID.")

# Count grades above 90
count_90_plus = 0
for student in students_list:
    for grade in student.grades:
        if grade > 90:
            count_90_plus += 1

print(f"Total grades above 90: {count_90_plus}")