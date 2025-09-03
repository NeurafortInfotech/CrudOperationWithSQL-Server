mport pyodbc
import os

# Keep creds here for the challenge. In production, use env vars or a secret manager.
SQL_SERVER_DRIVER = os.getenv("SQL_SERVER_DRIVER", "ODBC Driver 17 for SQL Server")
SQL_SERVER = os.getenv("SQL_SERVER", r"localhost\MSSQLSERVER02")
SQL_DATABASE = os.getenv("SQL_DATABASE", "TSO")
SQL_UID = os.getenv("SQL_UID", "pradeep")
SQL_PWD = os.getenv("SQL_PWD", "pradeep")

def get_connection():
    return pyodbc.connect(
        f"DRIVER={{{SQL_SERVER_DRIVER}}};"
        f"SERVER={SQL_SERVER};"
        f"DATABASE={SQL_DATABASE};"
        f"UID={SQL_UID};"
        f"PWD={SQL_PWD};"
    )