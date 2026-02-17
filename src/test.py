
import pyodbc

conn = pyodbc.connect(
    r"DRIVER=ODBC Driver 17 for SQL Server;"
    r"SERVER=HARIASUSI5\MSSQLSERVER_DEV;"
    r"DATABASE=InventoryDB;"
    r"UID=sa;"
    r"PWD=oracle;"
)

print("Connected successfully")
