import pymysql
from flask import current_app

def get_db_connection():
    connection = pymysql.connect(
        host=current_app.config["MYSQL_HOST"],
        user=current_app.config["MYSQL_USER"],
        password=current_app.config["MYSQL_PASSWORD"],
        database=current_app.config["MYSQL_DB"],
        port=current_app.config["MYSQL_PORT"],
        # Returns results as dict (key-value) to convert to JSON
        cursorclass=pymysql.cursors.DictCursor
    )
    return connection