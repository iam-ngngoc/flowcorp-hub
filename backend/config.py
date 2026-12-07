import os

class Config: 
    SECRET_KEY = os.getenv("SECRET_KEY") or "dev-secret-key-flowcorp-2026"

    # Cofigure to connect to MySQL
    MYSQL_HOST = "localhost"
    MYSQL_USER = "root"
    MYSQL_PASSWORD = ""
    MYSQL_DB = "flowcorp_db"
    MYSQL_PORT = 3306