# Student Registration Management System

## Project Description

The Student Registration Management System is a GUI-based desktop application developed using Python and Tkinter. The purpose of this project is to collect student information through a user-friendly form and store the entered data in a CSV file.

This project demonstrates the implementation of graphical user interfaces, form handling, file management, and data storage using Python.

## Project Objective

The main objective of this project is to:

* Collect student details through a GUI form.
* Store student records permanently in a CSV file.
* Provide a simple and easy-to-use interface.
* Demonstrate Python GUI programming and file handling concepts.

---

## How the Project Works

### Step 1: Launch Application

When the program starts, a Tkinter window is created with the title:

**APPLICATION FORM FOR STUDENT**

The form contains various input fields for student information.


### Step 2: Enter Student Information

The user enters:

* Name
* Father Name
* Mother Name
* Email Address
* Gender
* Student Mobile Number
* Parent Mobile Number
* Temporary Address
* Permanent Address
* Profession
* Course


### Step 3: Click Submit Button

When the Submit button is clicked:

1. The application collects all values from the form.
2. It checks whether the CSV file already exists.
3. If the file does not exist, column headers are created.
4. The student information is appended to the CSV file.
5. The entered information is displayed in the terminal.
6. A success message is shown using a popup window.
7. All input fields are cleared for the next entry.


### Step 4: Data Storage

Student records are stored in:

**student_data.csv**

Example:

Name,Father Name,Mother Name,Email,Gender,Student Mobile,Parent Mobile,Temporary Address,Permanent Address,Profession,Course

Test User,Test Father,Test Mother,[test@example.com](mailto:test@example.com),Male,1234567890,0987654321,Test City,Test City,Student,B.Tech

This allows the records to be viewed later using Microsoft Excel, Google Sheets, or any CSV reader.

---

## Technologies Used

### Python

Used as the primary programming language for developing the application.

### Tkinter

Used to create the graphical user interface including:

* Labels
* Text Boxes
* Buttons
* Radio Buttons
* Dropdown Menus (Combobox)

### CSV Module

Used to store student records in CSV format.

### OS Module

Used to check whether the CSV file already exists before creating headers.

### MessageBox

Used to display success notifications after data submission.

---

## Main Functions Used

### submit_form()

**Purpose:**

* Collects all user input.
* Creates CSV headers if required.
* Stores student information in the CSV file.
* Prints entered data in the terminal.
* Clears form fields after successful submission.

---

### clear_form()

**Purpose:**

* Removes all entered values from the form.
* Resets the form for new entries.

---

### popup()

**Purpose:**

* Displays a success message after the student data is saved.

---

### submt()

**Purpose:**

* Calls `submit_form()`
* Calls `popup()`

This function is connected to the Submit button.

---

## Features

* GUI-based application
* Student registration form
* CSV file storage
* Success notification popup
* Clear button functionality
* Gender selection using radio buttons
* Profession selection using dropdown menu
* Course selection using dropdown menu
* Automatic CSV header creation

---

## Project Structure

Student Registration Management System/

│

├── practice1.py

├── student_data.csv

└── README.md

---

## How to Run the Project

### Step 1: Install Python

Make sure Python is installed on your system.

Check version:

python --version

---

### Step 2: Open Terminal

Navigate to the project folder:

cd "practice project 1"

---

### Step 3: Run the Application

python practice1.py

---

### Step 4: Fill the Form

Enter the required student details and click the Submit button.

---

## Output

After clicking Submit:

* Student data is saved in the student_data.csv file.
* A success message is displayed.
* The entered information is printed in the terminal.
* Input fields are cleared automatically.

---

## Current Limitations

The current version supports:

* Adding new student records

The current version does not support:

* Search Records
* Update Records
* Delete Records
* Database Connectivity

---

## Future Enhancements

Future versions can include:

* SQLite Database Integration
* MySQL Database Integration
* Search Student Records
* Update Existing Records
* Delete Student Records
* View Records in Table Format
* Login Authentication System
* Email Validation
* Mobile Number Validation
* Export Data to Excel

---

## Learning Outcomes

This project helped in understanding:

* Python Programming
* Tkinter GUI Development
* Event Handling
* CSV File Handling
* Functions and Modules
* User Input Management
* Data Storage Techniques

---

## Conclusion

The Student Registration Management System is a basic mini project that demonstrates how student information can be collected through a graphical user interface and stored in a structured CSV file. The project serves as a foundation for developing more advanced management systems using databases and CRUD operations.

---

## Author

Amir Khushroo


B.Tech CSE (Data Science & AI)

Mini Project: Student Registration Management System
