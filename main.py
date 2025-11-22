import time

# Database of Expanded Midterm Questions (Python & SQL)
midterm_data = {
    1: """
=== 1. Dictionary Access ===
[Question]
Create a dictionary inventory = {'RAM_Modules': 100, 'SSD_Drives': 50}. 
Print the quantity of 'SSD_Drives'.

[Answer]
# Step 1: Create the dictionary
# Dictionaries store data in key:value pairs.
inventory = {
    'RAM_Modules': 100, 
    'SSD_Drives': 50
}

# Step 2: Access the value
# We use square brackets [] with the specific Key to get the Value.
qty = inventory['SSD_Drives']

print(f"Quantity found: {qty}")

[Explanation]
Dictionaries are unordered collections. You cannot access them by index number (like list[0]). 
You must access them by their 'Key' name. 
If you try to access a key that doesn't exist, Python will throw a KeyError.
""",

    2: """
=== 2. for Loop with range() ===
[Question]
Use the three-argument range() function in a for loop to print all odd numbers 
between 1 and 20 (inclusive).

[Answer]
# range(start, stop, step)
# start = 1 (we begin at 1)
# stop = 21 (we stop BEFORE 21, so 20 is included)
# step = 2 (we jump by 2 numbers: 1, 3, 5...)

for number in range(1, 21, 2):
    print(f"Odd number: {number}")

[Explanation]
The `range()` function generates a sequence of numbers. 
- The first argument is inclusive (included).
- The second argument is exclusive (not included).
- The third argument determines the increment (step). 
By stepping by 2 starting from 1, we inherently skip all even numbers.
""",

    3: """
=== 3. while Loop with break ===
[Question]
Write a while loop that continuously takes integer input from the user and stops (break) 
if the user enters a number greater than 100.

[Answer]
print("Enter a number greater than 100 to stop.")

while True:
    # Step 1: Get input and convert to integer
    user_input = int(input("Enter a number: "))
    
    # Step 2: Check condition
    if user_input > 100:
        print("Number is greater than 100. Breaking the loop!")
        break  # This immediately exits the loop
    
    # Step 3: Feedback if loop continues
    print(f"You entered {user_input}. Still inside loop...")

[Explanation]
`while True:` creates an infinite loop that will run forever unless stopped manually.
The `break` keyword is the only way to exit this specific loop structure programmatically.
""",

    4: """
=== 4. for Loop with continue ===
[Question]
Iterate through numbers 1 to 10. Use continue to skip printing the number 5, 
and print all other numbers.

[Answer]
for i in range(1, 11):
    # Check if the number is 5
    if i == 5:
        continue  # Skip the rest of the code inside the loop for this iteration
    
    # This line is skipped if i is 5
    print(i)

[Explanation]
The `continue` keyword tells Python: "Stop what you are doing for the CURRENT item, 
and immediately jump to the NEXT item in the loop."
Unlike `break`, `continue` does not stop the loop completely; it just skips one specific turn.
""",

    5: """
=== 5. Tuple Unpacking ===
[Question]
Define a tuple user_info = ("John", 30, "Engineer"). Use tuple unpacking to 
assign these values to three separate variables and print them.

[Answer]
# Define the tuple (tuples are immutable lists)
user_info = ("John", 30, "Engineer")

# Unpacking: Assigning items to variables based on position
# 1st item -> name, 2nd item -> age, 3rd item -> role
name, age, role = user_info

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Role: {role}")

[Explanation]
Tuple unpacking allows you to extract the elements of a tuple into variables in a single line.
IMPORTANT: The number of variables on the left must match the number of items in the tuple exactly, 
otherwise, you will get a ValueError.
""",

    6: """
=== 6. Dictionary Iteration ===
[Question]
Iterate through the inventory dictionary and print each key-value pair.

[Answer]
inventory = {'RAM_Modules': 100, 'SSD_Drives': 50}

# .items() returns a view of key-value pairs like tuples
for item_name, item_count in inventory.items():
    # We can use the variables directly inside the loop
    print(f"Item: {item_name}, Quantity: {item_count}")

[Explanation]
If you just loop `for x in inventory:`, you only get the Keys.
To get both keys and values simultaneously, you must call the `.items()` method.
""",

    7: """
=== 7. Set Operations ===
[Question]
Define A = {1, 2, 3, 4} and B = {3, 4, 5, 6}. Find the union and intersection.

[Answer]
# Sets are defined with curly braces {}, but no keys (unlike dictionaries)
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Union (|): Combines both sets, removing duplicates
union_set = A | B
print(f"Union (A | B): {union_set}")
# Result: {1, 2, 3, 4, 5, 6}

# Intersection (&): Finds only items present in BOTH sets
intersection_set = A & B
print(f"Intersection (A & B): {intersection_set}")
# Result: {3, 4}

[Explanation]
Sets are useful for mathematics logic.
- Union combines everything.
- Intersection finds common ground.
- Sets generally do not maintain order.
""",

    8: """
=== 8. List Comprehension (Simple) ===
[Question]
Use a list comprehension to create a new list containing the cube (x^3) of every number in [1, 2, 3, 4].

[Answer]
numbers = [1, 2, 3, 4]

# List Comprehension Syntax: [ expression for item in list ]
cubed_numbers = [num**3 for num in numbers]

print(cubed_numbers)
# Output: [1, 8, 27, 64]

[Explanation]
List comprehension is a shorter, cleaner way to create a new list based on an existing one.
Instead of writing a 3-line `for` loop with `.append()`, we do it all in one line.
""",

    9: """
=== 9. String Method Application ===
[Question]
Given "apple,banana,cherry", use .split() to make a list, then .join() to combine with hyphens.

[Answer]
data = "apple,banana,cherry"

# 1. Split the string at every comma
# Result: ['apple', 'banana', 'cherry']
fruit_list = data.split(",")
print(f"List: {fruit_list}")

# 2. Join the list elements using a hyphen separator
# Result: "apple-banana-cherry"
new_string = "-".join(fruit_list)
print(f"String: {new_string}")

[Explanation]
- `.split(delimiter)` turns a String into a List.
- `delimiter.join(list)` turns a List into a String.
They are essentially opposites.
""",

    10: """
=== 10. Function Definition & Return ===
[Question]
Define a function calculate_net(gross_salary, tax_rate) that returns the net salary.

[Answer]
# Define the function with two parameters
def calculate_net(gross_salary, tax_rate):
    # Calculate tax amount
    tax_amount = gross_salary * tax_rate
    
    # Calculate net
    net = gross_salary - tax_amount
    
    # Return value to where the function was called
    return net

# Call the function
my_salary = calculate_net(5000, 0.2) # 5000 salary, 20% tax
print(f"Net Salary: {my_salary}")

[Explanation]
The `return` keyword sends data back to the main program. Without `return`, 
the function would process the data but result in `None` when assigned to a variable.
""",

    11: """
=== 11. Scope (Local vs. Global) ===
[Question]
Define global COUNTER = 0. Write a function increment() using the global keyword.

[Answer]
COUNTER = 0  # Global variable (available everywhere)

def increment():
    global COUNTER  # Tell Python we want to modify the variable defined OUTSIDE
    COUNTER = COUNTER + 1
    print("Inside function, added 1")

print(f"Before: {COUNTER}")
increment()
print(f"After: {COUNTER}")

[Explanation]
By default, functions can READ global variables but cannot CHANGE them.
If you try to change `COUNTER` inside without `global`, Python creates a new 
local variable also named `COUNTER`, leaving the global one untouched.
""",

    12: """
=== 12. Infinite Arguments (*args) ===
[Question]
Write a function average(*args) that accepts any number of arguments and returns their average.

[Answer]
# The * creates a tuple of all arguments passed
def average(*args):
    # Calculate sum of all numbers
    total_sum = sum(args)
    
    # Calculate how many numbers there are
    count = len(args)
    
    # Return average
    return total_sum / count

# We can pass 3 arguments, or 5, or 100...
print(average(10, 20, 30))        # Output: 20.0
print(average(5, 5, 5, 5, 10))    # Output: 6.0

[Explanation]
`*args` stands for "Arguments". It allows a function to be flexible. 
Inside the function, `args` behaves exactly like a tuple.
""",

    13: """
=== 13. Lambda Function with filter() ===
[Question]
Filter a list of ages to keep only those greater than 25 using lambda.

[Answer]
ages = [12, 35, 22, 45, 60, 18]

# filter(function, iterable)
# The lambda checks: Is x > 25? Returns True or False.
adults = list(filter(lambda x: x > 25, ages))

print(adults)
# Output: [35, 45, 60]

[Explanation]
- `lambda x: x > 25` is a small, anonymous function defined inline.
- `filter` runs this function on every item in `ages`.
- If the lambda returns `True`, the item is kept. If `False`, it is removed.
""",

    14: """
=== 14. Basic Class & Object ===
[Question]
Define a class Product with a constructor. Create an object p1 and print its price.

[Answer]
class Product:
    # The Constructor (__init__)
    # Initializes the object's attributes when created
    def __init__(self, name, price):
        self.name = name   # Assign argument to the object's name
        self.price = price # Assign argument to the object's price

# Create an Instance (Object) of the class
p1 = Product("Laptop", 1200)

# Access attribute using dot notation
print(p1.price)

[Explanation]
Classes are blueprints. Objects are the actual houses built from the blueprints.
`self` refers to the specific object being created (e.g., `p1`).
""",

    15: """
=== 15. Class Method ===
[Question]
Add a method display_info() to the Product class that prints details.

[Answer]
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    # A method is a function inside a class
    def display_info(self):
        print(f"Product Name: {self.name}, Cost: ${self.price}")

p1 = Product("Phone", 800)
p1.display_info()

[Explanation]
Methods define the *behavior* of an object. Because we pass `self` to the method,
it can access the specific data (`name` and `price`) of the object calling it.
""",

    16: """
=== 16. Inheritance (Method) ===
[Question]
Create a derived class Student that inherits from Person and calls the parent's greet() using super().

[Answer]
# Parent Class (Base)
class Person:
    def greet(self):
        print("Hello! I am a Person.")

# Child Class (Derived)
class Student(Person):
    def greet(self):
        super().greet()  # Call the Parent's greet function first
        print("And I am also a Student.")

s1 = Student()
s1.greet()

# Output:
# Hello! I am a Person.
# And I am also a Student.

[Explanation]
Inheritance allows `Student` to gain all features of `Person`.
`super()` is a special function that allows the child to access methods from the parent class that it might have overridden.
""",

    17: """
=== 17. Database & Table Creation (SQL) ===
[Question]
Write SQL to create database SchoolDB and table Students.

[Answer (SQL)]
-- 1. Create the container (Database)
CREATE DATABASE SchoolDB;

-- 2. Select the DB (implied in some systems)
USE SchoolDB;

-- 3. Create the Table structure
CREATE TABLE Students (
    StudentID INT PRIMARY KEY,  -- Integer, Unique ID for every row
    Name VARCHAR(100),          -- Text up to 100 chars
    Grade INT                   -- Integer number
);

[Explanation]
`PRIMARY KEY` ensures that `StudentID` is unique and cannot be empty (NULL).
`VARCHAR` is used for variable-length text (saving space compared to fixed text).
""",

    18: """
=== 18. Data Insertion (SQL) ===
[Question]
Write two separate INSERT statements to add students.

[Answer (SQL)]
-- Insert first student
INSERT INTO Students (StudentID, Name, Grade) 
VALUES (1, 'John Doe', 85);

-- Insert second student
INSERT INTO Students (StudentID, Name, Grade) 
VALUES (2, 'Bob Williams', 65);

[Explanation]
The order of values in the `VALUES` parentheses must exactly match the order of columns listed in `INSERT INTO`.
Strings must be wrapped in single quotes `' '`.
""",

    19: """
=== 19. Selecting All Data (SQL) ===
[Question]
Write the SQL query to retrieve all columns from the Students table.

[Answer (SQL)]
SELECT * FROM Students;

[Explanation]
The asterisk `*` is a wildcard meaning "All Columns".
This is the most basic query to view your raw data.
""",

    20: """
=== 20. Selecting Filtered Data (SQL) ===
[Question]
Retrieve the Name and Grade of all students where Grade is greater than 85.

[Answer (SQL)]
SELECT Name, Grade 
FROM Students 
WHERE Grade > 85;

[Explanation]
- `SELECT Name, Grade`: We only fetch specific columns, not all of them.
- `WHERE`: This clause filters the rows. Only rows meeting the condition are returned.
""",

    21: """
=== 21. Updating Data (SQL) ===
[Question]
Change the Grade of 'Bob Williams' to 90.

[Answer (SQL)]
UPDATE Students 
SET Grade = 90 
WHERE Name = 'Bob Williams';

[Explanation]
**CRITICAL:** Always include a `WHERE` clause in an UPDATE statement. 
If you forget `WHERE Name = ...`, SQL will update the grade of **EVERY** student in the table to 90.
""",

    22: """
=== 22. Deleting Data (SQL) ===
[Question]
Remove all students where Grade is less than 70.

[Answer (SQL)]
DELETE FROM Students 
WHERE Grade < 70;

[Explanation]
Like UPDATE, the `WHERE` clause is vital. 
If you run `DELETE FROM Students;` without a condition, it will wipe the entire table clean.
""",

    23: """
=== 23. Aggregate Function - Count (SQL) ===
[Question]
Find the total number of students in the table.

[Answer (SQL)]
SELECT COUNT(*) AS TotalStudents 
FROM Students;

[Explanation]
`COUNT(*)` counts how many rows exist in the result set. 
`AS TotalStudents` gives the result column a nice, readable name (Alias).
""",

    24: """
=== 24. Aggregate Function - Average (SQL) ===
[Question]
Calculate the average Grade of all students.

[Answer (SQL)]
SELECT AVG(Grade) AS AverageScore 
FROM Students;

[Explanation]
`AVG()` is an aggregate function that takes a numeric column, sums all values, and divides by the count.
""",

    25: """
=== 25. Aggregate Function - Max/Min (SQL) ===
[Question]
Find the highest and lowest Grade in a single query.

[Answer (SQL)]
SELECT MAX(Grade) AS HighestScore, MIN(Grade) AS LowestScore 
FROM Students;

[Explanation]
You can use multiple aggregate functions in one SELECT statement.
`MAX()` finds the largest value, `MIN()` finds the smallest.
""",

    26: """
=== 26. Grouping Data (SQL) ===
[Question]
Count the number of students for each unique Grade.

[Answer (SQL)]
SELECT Grade, COUNT(*) AS StudentCount
FROM Students 
GROUP BY Grade;

[Explanation]
`GROUP BY` groups identical data. 
If three students have a grade of 90, this query groups them into one row (Grade: 90) and counts them (Count: 3).
""",

    27: """
=== 27. String Function (LIKE) (SQL) ===
[Question]
Find all students whose Name starts with the letter 'A'.

[Answer (SQL)]
SELECT * FROM Students 
WHERE Name LIKE 'A%';

[Explanation]
The `LIKE` operator is used for pattern matching.
The `%` symbol is a wildcard that means "any characters".
`'A%'` means: Starts with 'A', followed by anything.
`'%A'` would mean: Ends with 'A'.
""",

    28: """
=== 28. Dropping Table & Database (SQL) ===
[Question]
Delete the Students table and then the SchoolDB database.

[Answer (SQL)]
-- Deletes the table and all its data permanently
DROP TABLE Students;

-- Deletes the entire database and all tables inside it
DROP DATABASE SchoolDB;

[Explanation]
`DROP` is very dangerous. Unlike `DELETE` (which removes rows), `DROP` destroys the actual structure. 
There is usually no "Undo" for a DROP command.
""",

    29: """
=== 29. Adding a Column (SQL) ===
[Question]
Add a new column named BirthDate (DATE type) to the Students table.

[Answer (SQL)]
ALTER TABLE Students 
ADD BirthDate DATE;

[Explanation]
`ALTER TABLE` is used to modify the structure of an existing table (adding columns, removing columns, changing data types) without deleting the data already inside it.
""",

    30: """
=== 30. Database Backup (SQL) ===
[Question]
Write the basic T-SQL command to perform a full backup of the SchoolDB database.

[Answer (T-SQL / SQL Server)]
BACKUP DATABASE SchoolDB 
TO DISK = 'C:\\backups\\SchoolDB.bak';

[Explanation]
This syntax is specific to **Microsoft SQL Server (T-SQL)**.
It creates a full copy of the database structure and data and saves it to the specified file path (`.bak` file).
MySQL and PostgreSQL use different command-line tools (like `mysqldump`) rather than a direct SQL command like this.
"""
}

def main():
    while True:
        try:
            print("\n" + "-"*60)
            user_input = input("enter question:").strip()

            if user_input.lower() in ['exit', 'quit', 'q']:
                break

            if not user_input:
                continue

            q_ids = user_input.split()
            found_any = False

            for q_id in q_ids:
                if q_id.isdigit():
                    q_num = int(q_id)
                    if q_num in midterm_data:
                        print(midterm_data[q_num])
                        found_any = True
                        if len(q_ids) > 1:
                            time.sleep(0.5)
                    else:
                        print(f"pls 1-30")
                else:
                    print(f"\n{q_id}' is invalid")

        except KeyboardInterrupt:
            print("\n bye bitch")
            break
        except Exception as e:
            print(f" this is my error: {e}")

if __name__ == "__main__":
    main()
