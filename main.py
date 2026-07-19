from utils.file_handler import check_file_exists
from utils.file_handler import read_csv_file
from utils.validation import validate_employee_data
from api.employee_api import create_employee
from database.db_connection import (
    create_connection,
    create_employee_table,
    insert_employee_records
)
from services.pdf_service import generate_employee_report
from utils.logger import setup_logger
from utils.file_handler import archive_file

logger = setup_logger()
file_path = "input/employees.csv"

if check_file_exists(file_path):
    print("File exists.")
    logger.info("Employees CSV file found.")
    df = read_csv_file(file_path)
    print(df.head())
    logger.info("Employees CSV file read successfully.")
    validate_employee_data(df)
    logger.info("validated Employees CSV file.")
    employee_data = {

        "FIRST_NAME": df.iloc[0]["FIRST_NAME"],
        "LAST_NAME": df.iloc[0]["LAST_NAME"],
        "EMAIL": df.iloc[0]["EMAIL"],
        "JOB_ID": df.iloc[0]["JOB_ID"],
        "SALARY": str(df.iloc[0]["SALARY"])

    }

    response = create_employee(employee_data)

    print(response.status_code)
    print(response.json())
    logger.info("Employee API call completed successfully.")
    connection = create_connection()
    create_employee_table(connection)
    print("Employee table created successfully.")
    logger.info("Employee Table created successfully.")
    insert_employee_records(connection, df)
    print("Employee records inserted successfully.")
    logger.info("Employee records inserted successfully.")

    generate_employee_report(df)
    print("Employee PDF report generated successfully.")
    logger.info("Employee PDF Report created successfully.")

    archive_file(file_path)
    print("Employees CSV file archived successfully.")
    logger.info("Employees CSV file archived successfully.")
else:
    print("File not found.")


