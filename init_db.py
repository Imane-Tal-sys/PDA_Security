import pyodbc

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost,1433;"
    "DATABASE=master;"
    "UID=sa;"
    "PWD=YourStrong!Passw0rd;"
    "TrustServerCertificate=yes;"
)
conn = pyodbc.connect(conn_str)
conn.autocommit = True
cursor = conn.cursor()

# Créer la base de données (si pas déjà faite)
cursor.execute("IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'PDA_DB_PB') CREATE DATABASE PDA_DB_PB")
cursor.execute("USE PDA_DB_PB")

# Lire et exécuter le script SQL (assurez-vous que le fichier est dans le projet)
with open("SCRIPT_DB_PB_s.txt", "r", encoding="utf-8") as f:
    sql_script = f.read()
for command in sql_script.split("GO"):
    if command.strip():
        cursor.execute(command)
cursor.close()
conn.close()
print("Base de données initialisée.")