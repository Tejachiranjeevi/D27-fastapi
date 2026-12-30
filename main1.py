# import mysql.connector

# def GET_connection():
#     connection = mysql.connector.connect(
#         user="root",
#         host="localhost",
#         password="chiru@2003",
#         database="api_db"
#     )

#     print("Database connected successfully")

#     return connection

# import mysql.connector
# connection=mysql.connector.connect(
#     user="root",
#     host="localhost",
#     password="chiru@2003",
#     database="api_db"
# )
# print("Databse conneted successfully")




import os
import psycopg2

def get_connection():
    connection = psycopg2.connect(
        user="avnadmin",
        host="postgresql-sample-kalavalapallitejachiranjeevi-7784.e.aivencloud.com",
        password=os.getenv("DB_PASSWORD"),
        database="defaultdb",
        port="16639",
        sslmode="require"
    )

    return connection




# connection = get_connection()
# cursor = connection.cursor()

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS emp (
#         emp_id INT PRIMARY KEY,
#         name VARCHAR(100),
#         salary NUMERIC(10,2),
#         dep VARCHAR(100),
#         mobile VARCHAR(15)
#     )
# """)

# connection.commit()

# print("Employee table created successfully")

# cursor.close()
# connection.close()





# import os
# import psycopg2
# from dotenv import load_dotenv

# load_dotenv()

# connection = psycopg2.connect(
#     user=os.getenv("PGUSER"),
#     host=os.getenv("PGHOST"),
#     password=os.getenv("PGPASSWORD"),
#     database=os.getenv("PGDATABASE"),
#     port=os.getenv("PGPORT"),
#     sslmode=os.getenv("PGSSLMODE")
# )

# print("Database connected successfully")