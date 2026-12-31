# Contact Management System

## Project Overview
The Contact Management System is a Python-based console application developed using functions and dictionaries. It allows users to efficiently manage contact information, including names, phone numbers, email addresses, addresses, and contact groups.

## Features
- Add new contacts.
- Search contacts by partial name or phone number.
- Update existing contact details.
- Delete contacts with confirmation.
- Display all saved contacts.
- Validate phone numbers and email addresses.
- Save and load contact information using JSON.
- Create contact data backups.
- Export contacts to CSV.
- Display contact statistics.

## Technologies Used
- Python
- Dictionaries
- Functions
- JSON
- CSV
- Regular Expressions
- File Handling
- Exception Handling

## Project Structure
```text
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore
```

## How to Run the Project

1. Clone the repository:
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:
```bash
cd week3-contact-manager
```

3. Run the application:
```bash
python contacts_manager.py
```

## Run Tests
```bash
python -m unittest test_contacts.py
```

## Data Storage
Contact information is stored in a JSON file named `contacts_data.json`, allowing data to remain available after restarting the application.

## Learning Outcomes
- Understanding Python dictionaries.
- Implementing functions and CRUD operations.
- Applying input validation.
- Working with JSON and CSV files.
- Handling exceptions.
- Developing menu-driven applications.

## Conclusion
This project demonstrates the practical implementation of Python functions and dictionaries through a Contact Management System. It improves understanding of data management, file handling, validation, and basic software development concepts.