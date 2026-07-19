import sqlite3


def create_connection():

    connection = sqlite3.connect("employee.db")

    return connection

def create_employee_table(connection):

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (

            EMPLOYEE_ID INTEGER PRIMARY KEY,
            FIRST_NAME TEXT,
            LAST_NAME TEXT,
            EMAIL TEXT,
            PHONE_NUMBER TEXT,
            HIRE_DATE TEXT,
            JOB_ID TEXT,
            SALARY REAL,
            COMMISSION_PCT REAL,
            MANAGER_ID INTEGER,
            DEPARTMENT_ID INTEGER

        )
    """)

    connection.commit()

def insert_employee_records(connection, df):

    cursor = connection.cursor()

    for index, row in df.iterrows():

        cursor.execute("""

        INSERT INTO employees VALUES
        (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            row["EMPLOYEE_ID"],
            row["FIRST_NAME"],
            row["LAST_NAME"],
            row["EMAIL"],
            row["PHONE_NUMBER"],
            row["HIRE_DATE"],
            row["JOB_ID"],
            row["SALARY"],
            row["COMMISSION_PCT"],
            row["MANAGER_ID"],
            row["DEPARTMENT_ID"]

        ))

    connection.commit()