from dotenv import load_dotenv
import os
import pyodbc

# Load environment variables from a .env file into the application's environment.
load_dotenv()

# Establish a connection to the SQL Server database using environment variables for configuration.
def get_connection():

    server = os.getenv("SQL_SERVER")
    database = os.getenv("SQL_DATABASE")
    username = os.getenv("SQL_USERNAME")
    password = os.getenv("SQL_PASSWORD")
    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )
    # Return a connection object that can be used to interact with the database.
    return pyodbc.connect(connection_string)

