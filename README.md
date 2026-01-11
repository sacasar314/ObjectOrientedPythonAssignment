# Student Management System (Python Practice)

This project demonstrates Object-Oriented Programming (OOP) concepts and the manipulation of fundamental Python data structures. It implements a `Student` class and performs various operations using lists, tuples, sets, dictionaries, and regular expressions.

## 📂 File Structure

- `student_system.py`: The main Python script containing all logic and execution flows.

## 🚀 Features

The script is divided into 6 distinct parts, covering the following concepts:

### Part 1: Class Definition
- Defines a `Student` class with attributes: `name`, `email`, and `grades`.
- Includes methods to:
  - Add grades (`add_grade`).
  - Calculate averages (`average_grade`).
  - Display student details (`display_info`).

### Part 2: Object Manipulation
- Creates multiple `Student` objects.
- Modifies object state by adding new data dynamically.
- Prints averages.

### Part 3: Dictionaries & Sets
- Maps student emails to their respective objects. Includes safe retrieval using `.get()`.
- Aggregates grades from all students to identify unique scores, effectively removing duplicates.

### Part 4: Tuples & Immutability
- Converts lists into tuples.
- **Error Handling:** Intentionally attempts to modify a tuple inside a `try/except` block to demonstrate Python's immutability rules.

### Part 5: List Operations
- Uses stack-like operations (`.pop()`) to remove data.
- Demonstrates list indexing (accessing the first and last elements).
- Uses `len()` for list sizing.

### Part 6: Bonus (Regex & Algorithms)
- **Regex:** Validates email formats using the `re` library (Pattern: `name@domain.com`).
- **Algorithm:** Iterates through nested data structures to count grades satisfying a specific condition (> 90).

