import re

def validate_mandatory_fields(df):

    mandatory_columns = [
        "EMPLOYEE_ID",
        "FIRST_NAME",
        "LAST_NAME",
        "EMAIL"
    ]
    print(f"Total Employee Records : {len(df)}")

    for column in mandatory_columns:
        if df[column].isnull().any():
            print(f"{column} contains null values.")
        else:
            print(f"{column} is valid.")

def validate_duplicate_employee_ids(df):

    if df["EMPLOYEE_ID"].duplicated().any():
        print("Duplicate EMPLOYEE_IDs found.")
    else:
        print("No duplicate EMPLOYEE_IDs found.")

def validate_email_ids(df):

    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    invalid_emails = []

    for email in df["EMAIL"]:

        if not re.match(email_pattern, str(email)):
            invalid_emails.append(email)

    if invalid_emails:
        print(f"Total Invalid Email IDs: {len(invalid_emails)}")
        print("Invalid Email IDs found:")
        print(invalid_emails)
    else:
        print("All Email IDs are valid.")

def validate_employee_data(df):

    validate_mandatory_fields(df)

    validate_duplicate_employee_ids(df)

    validate_email_ids(df)
