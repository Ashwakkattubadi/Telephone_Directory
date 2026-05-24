# Contact Management System

A simple command-line based Contact Management System built using Python.

This project allows users to:

* Add contacts
* View all contacts
* Search contacts
* Update contact details
* Delete contacts

The project demonstrates the use of:

* Dictionaries
* Tuples
* Sets
* Functions
* Loops
* Match-case statements
* CRUD operations in Python

---

## Features

### 1. Add Contact

Add a new contact with:

* Name
* Phone Number
* Email Address

The system also prevents:

* Duplicate contact names
* Duplicate phone numbers

---

### 2. Show Contacts

Displays all saved contacts.

---

### 3. Search Contact

Search a contact using the contact name.

---

### 4. Update Contact

Update:

* Phone number
* Email address

for an existing contact.

---

### 5. Delete Contact

Remove a contact from the contact book.

---

## Technologies Used

* Python 3

---

## Data Structures Used

| Data Structure | Purpose                         |
| -------------- | ------------------------------- |
| Dictionary     | Store contacts                  |
| Tuple          | Store phone and email           |
| Set            | Prevent duplicate phone numbers |

---

## Project Structure

```text id="f3n8xp"
telephone-directory/
│
├── telephone_directory.py
└── README.md
```

---

## How to Run

### 1. Clone Repository

```bash id="g8m2vd"
git clone https://github.com/Ashwakkattubadi/Telephone_Directory.git
```

---

### 2. Move into Project Folder

```bash id="v5r1tc"
cd telephone-directory
```

---

### 3. Run the Program

```bash id="q9k4pm"
python telephone_directory.py
```

---

## Sample Menu

```text id="z7w2lf"
------MAIN MENU------
1) ADD CONTACT
2) SHOW CONTACTS
3) SEARCH CONTACT
4) UPDATE CONTACT
5) DELETE CONTACT
6) EXIT
```

---

## Sample Output

```text id="y4x8nt"
ENTER DETAILS
ENTER NAME :- Ashwak
ENTER NUMBER :- 9876543210
ENTER EMAIL :- ashwak@gmail.com

ADDED CONTACT SUCCESSFULLY
```

---

## Concepts Practiced

This project helped practice:

* CRUD operations
* User input handling
* Functions
* Loops
* Data validation
* Python collections
* Conditional statements
* CLI application structure

---

## Future Improvements

Possible upgrades:

* Store contacts permanently using files or databases
* Add GUI using Tkinter
* Add contact sorting
* Add email validation
* Add export/import functionality

---

## Author

Made by Ashwak Kattubadi
