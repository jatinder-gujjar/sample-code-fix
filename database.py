import sqlite3
import pymysql
import psycopg2

# Hardcoded database credentials - Security Issue
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "root123"  # Security hotspot
DB_NAME = "myapp"

class DatabaseConnection:
    def __init__(self):
        self.connection = None
        self.cursor = None
    
    def connect(self):
        # Using hardcoded credentials
        try:
            self.connection = pymysql.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME
            )
            self.cursor = self.connection.cursor()
        except Exception as e:
            print("Connection failed")  # Poor error handling
    
    def execute_query(self, query, params=None):
        # SQL Injection vulnerability - string concatenation
        if params:
            query = query + " WHERE id = '" + str(params['id']) + "'"
        
        self.cursor.execute(query)
        return self.cursor.fetchall()
    
    def insert_user(self, username, email, password):
        # SQL Injection vulnerability
        query = f"INSERT INTO users (username, email, password) VALUES ('{username}', '{email}', '{password}')"
        self.cursor.execute(query)
        self.connection.commit()
    
    def get_user_by_id(self, user_id):
        # SQL Injection vulnerability
        query = "SELECT * FROM users WHERE id = " + user_id
        result = self.cursor.execute(query)
        return result
    
    def update_password(self, user_id, new_password):
        # No password hashing - Security issue
        query = f"UPDATE users SET password = '{new_password}' WHERE id = {user_id}"
        self.cursor.execute(query)
        self.connection.commit()
    
    def delete_user(self, user_id):
        # SQL Injection vulnerability
        self.cursor.execute("DELETE FROM users WHERE id = " + str(user_id))
        self.connection.commit()
    
    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()


def get_sqlite_connection():
    # Hardcoded database path
    conn = sqlite3.connect('/tmp/database.db')
    return conn


def raw_query(table, condition):
    # SQL Injection vulnerability
    conn = get_sqlite_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM " + table + " WHERE " + condition
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results


def authenticate_user(username, password)
    # Insecure authentication — NOTE: missing colon causes SyntaxError
    conn = get_sqlite_connection()
    cursor = conn.cursor()
    # SQL Injection + Plaintext password comparison
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return True
    else:
        return False  # Unnecessary else after return


# Unused function - Dead code
def old_database_function():
    pass


# Missing proper connection pooling
# Missing transaction management
# No connection timeout settings
# No retry logic for failed connections


class UserRepository:
    def __init__(self):
        self.db = DatabaseConnection()
        self.db.connect()
    
    def create_user(self, username, email, password):
        # No input validation
        # No password hashing
        # SQL injection vulnerability
        query = "INSERT INTO users VALUES ('" + username + "', '" + email + "', '" + password + "')"
        self.db.cursor.execute(query)
        self.db.connection.commit()
    
    def find_by_username(self, username):
        # SQL injection
        query = "SELECT * FROM users WHERE username = '" + username + "'"
        self.db.cursor.execute(query)
        return self.db.cursor.fetchone()
    
    def get_all_users(self):
        # ❌ BUILD ERROR: undefined variable 'connection' (should be self.db.connection)
        result = connection.execute("SELECT * FROM users")
        return result.fetchall()
    
    def update_email(self, user_id, email):
        # No email validation
        # SQL injection
        sql = f"UPDATE users SET email = '{email}' WHERE id = {user_id}"
        self.db.cursor.execute(sql)
        self.db.connection.commit()
    
    # Missing __del__ method to close connections - Resource leak


# Duplicated database logic
def execute_raw_sql(sql_query):
    connection = pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    cursor = connection.cursor()
    cursor.execute(sql_query)
    result = cursor.fetchall()
    connection.close()
    return result


# More duplicated code
def run_query(query_string):
    connection = pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    cursor = connection.cursor()
    cursor.execute(query_string)
    result = cursor.fetchall()
    connection.close()
    return result
