# Contact Management System

## Project Description

A comprehensive Contact Management System built using Python.
This project demonstrates the use of:

* Functions
* Dictionaries
* String methods
* File handling
* JSON operations
* CSV export
* Input validation
* Error handling

The system allows users to add, search, update, delete, and manage contacts efficiently.

---

# Features

✅ Add New Contacts
✅ Search Contacts (Partial Search Supported)
✅ Update Existing Contacts
✅ Delete Contacts
✅ View All Contacts
✅ Export Contacts to CSV
✅ Save Contacts Automatically in JSON
✅ Load Contacts on Startup
✅ Phone Number Validation
✅ Email Validation
✅ Contact Statistics
✅ User-Friendly Menu Interface
✅ Error Handling

---

# Technologies Used

* Python 3
* JSON
* CSV
* Regular Expressions (`re`)
* Dictionaries
* Functions

---

# Project Structure

```text id="4iq6jg"
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore
```

---

# How to Run the Project

## Step 1: Open Terminal

Navigate to the project folder:

```bash id="cqk8zd"
cd week3-contact-manager
```

---

## Step 2: Run the Program

```bash id="s0cz11"
python contacts_manager.py
```

---

## Step 3: Run Test Cases

```bash id="6ob7iv"
python test_contacts.py
```

---

# Sample Menu

```text id="7tr4zq"
====================================
     CONTACT MANAGEMENT SYSTEM
====================================

1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. View Statistics
8. Exit
```

---

# Sample Output

```text id="1l4w9w"
--- ADD CONTACT ---

Enter name: John Doe
Enter phone number: +1 234 567 8900
Enter email: john@example.com
Enter address: New York
Enter group: Friends

✅ Contact 'John Doe' added successfully!
```

---

# Data Structure

```python id="7j6jfu"
contacts = {
    "John Doe": {
        "phone": "1234567890",
        "email": "john@example.com",
        "address": "New York",
        "group": "Friends"
    }
}
```

---

# What I Learned

* Creating reusable functions using `def`
* Using dictionaries for storing structured data
* Working with nested dictionaries
* File handling using JSON
* Exporting data to CSV
* Input validation using Regular Expressions
* Error handling with try-except
* Building menu-driven applications

---

# Challenges Faced

## Challenge 1:

Handling duplicate contact names.

### Solution:

Added checks before saving new contacts.

---

## Challenge 2:

Validating phone numbers and emails.

### Solution:

Used Regular Expressions (`re`) for flexible validation.

---

## Challenge 3:

Saving and loading data.

### Solution:

Used JSON file operations with proper exception handling.

---

# Future Improvements

* GUI using Tkinter
* SQLite database support
* Password authentication
* Contact sorting
* Favorite contacts feature
* Birthday reminders

---

# Author

Developed as part of Week 3 Python Functions & Dictionaries Project.

```
```
