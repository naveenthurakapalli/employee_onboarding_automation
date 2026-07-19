# Employee Onboarding Automation System

## Overview

The Employee Onboarding Automation System is an end-to-end Python-based RPA automation project that processes employee onboarding data from a CSV file. The automation validates employee records, integrates with a REST API, stores data in a SQLite database, generates PDF reports, maintains execution logs, and archives processed files.

This project demonstrates real-world Python automation concepts commonly used in RPA and backend automation projects.

---

## Project Workflow

```
Employee CSV File
        |
        v
File Validation
        |
        v
CSV Processing
        |
        v
Employee Data Validation
        |
        v
REST API Integration
        |
        v
SQLite Database Operations
        |
        v
PDF Report Generation
        |
        v
Logging
        |
        v
File Archiving
        |
        v
Automation Completed Successfully
```

---

## Features

- File existence validation.
- CSV file processing using Pandas.
- Mandatory field validation.
- Duplicate Employee ID validation.
- Email ID validation.
- REST API integration using Requests library.
- SQLite database connectivity.
- Employee table creation.
- Bulk employee record insertion.
- PDF report generation.
- Project-level logging.
- Automatic file archiving.
- Modular and reusable project structure.

---

## Project Structure

```
employee_onboarding_automation/

│
├── api/
│       employee_api.py
│
├── database/
│       db_connection.py
│
├── input/
│       employees.csv
│
├── services/
│       pdf_service.py
│
├── utils/
│       file_handler.py
│       validation.py
│       logger.py
│
├── archive/
│
├── employee.db
├── Employee_Report.pdf
├── automation.log
├── main.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

| Technology | Purpose |
|-----------|-----------|
| Python | Automation Development |
| Pandas | CSV Processing |
| Requests | REST API Integration |
| SQLite | Database Operations |
| ReportLab | PDF Generation |
| Logging | Execution Logs |
| shutil | File Archiving |

---

## Modules

### File Handler Module

Responsible for:

- Checking whether the CSV file exists.
- Reading employee data from the CSV file.
- Archiving processed files.

---

### Validation Module

Performs:

- Mandatory field validation.
- Duplicate Employee ID validation.
- Email ID validation.
- Employee record count validation.

---

### API Module

Responsible for:

- Creating employee records through REST API calls.
- Sending employee information as JSON payload.
- Handling API responses.

---

### Database Module

Responsible for:

- Creating SQLite database connection.
- Creating employee table.
- Inserting employee records into the database.

---

### PDF Generation Module

Responsible for generating:

- Employee onboarding report.
- Total employee record summary.

---

### Logging Module

Maintains:

- Automation execution logs.
- Success messages.
- Validation messages.
- Processing status.

---

### Archive Module

Responsible for:

- Moving processed employee CSV files from the input folder to the archive folder.

---

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd employee_onboarding_automation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

## Required Libraries

```
pandas
requests
reportlab
```

---

## Running the Project

Execute the following command:

```bash
python main.py
```

---

## Sample Output

```
File exists.

Total Employee Records : 50

Mandatory fields validated successfully.

No duplicate Employee IDs found.

Employee API call completed successfully.

Employee table created successfully.

Employee records inserted successfully.

Employee PDF report generated successfully.

Employees CSV file archived successfully.
```

---

## Future Enhancements

- Email notifications.
- Scheduler integration.
- Unit testing.
- Exception handling enhancements.
- Docker support.
- Cloud deployment.
- CI/CD pipeline integration.
- Multiple file processing support.

---

## Skills Demonstrated

This project demonstrates:

- Python Automation
- REST API Integration
- RPA Concepts
- CSV Processing
- Data Validation
- SQL and SQLite
- PDF Report Generation
- Logging
- File Handling
- Modular Project Design
- End-to-End Automation Workflow

---

## Author

**Naveen Thurkapalli**

Python RPA Automation Project