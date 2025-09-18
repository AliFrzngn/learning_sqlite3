import sqlite3
from sqlite3 import Error

class DataBaseConnection:
    def __init__(self, mydb):
        self.mydb = mydb
        self.con = sqlite3.connect(mydb)
        self.cur = self.con.cursor()
        
    def connect_db(self):
        try:
            self.con = sqlite3.connect(self.mydb)
            return self.con
        except Error as e:
            print(e)

    def close_db(self):
        if self.con:
            self.con.close()

class TableManager:
    def __init__(self, db_connection):
        self.db = db_connection
        self.valid_types = ['INTEGER', 'TEXT', 'REAL', 'BLOB', 'NULL']
    
    def create_table(self, table_name, columns):
        """
        Create a new table with the specified columns
        columns should be a list of tuples: [(name, type, constraints), ...]
        Example: [('id', 'INTEGER', 'PRIMARY KEY'), ('name', 'TEXT', 'NOT NULL')]
        """
        column_defs = []
        for col in columns:
            name, col_type, constraints = col
            if col_type.upper() not in self.valid_types:
                raise ValueError(f"Invalid column type: {col_type}")
            column_defs.append(f"{name} {col_type.upper()} {constraints}")
        
        query = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            {', '.join(column_defs)}
        )
        """
        try:
            self.db.cur.execute(query)
            self.db.con.commit()
            return True
        except Error as e:
            print(f"Error creating table: {e}")
            return False


    def table_exists(self, table_name):
        """Check if a table exists in the database"""
        query = "SELECT name FROM sqlite_master WHERE type='table' AND name=?"
        try:
            self.db.cur.execute(query, (table_name,))
            return self.db.cur.fetchone() is not None
        except Error as e:
            print(f"Error checking table existence: {e}")
            return False

    def get_table_info(self, table_name):
        """Get table structure information"""
        query = f"PRAGMA table_info({table_name})"
        try:
            self.db.cur.execute(query)
            return self.db.cur.fetchall()
        except Error as e:
            print(f"Error getting table info: {e}")
            return []

    def insert_record(self, table_name, columns, values):
        """Insert a record into the specified table"""
        if not columns or not values:
            return False
            
        placeholders = ', '.join(['?' for _ in values])
        column_names = ', '.join(columns)
        query = f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})"
        
        try:
            self.db.cur.execute(query, values)
            self.db.con.commit()
            return True
        except Error as e:
            print(f"Error inserting record: {e}")
            return False

    def get_all_records(self, table_name):
        """Get all records from the specified table"""
        query = f"SELECT * FROM {table_name}"
        try:
            self.db.cur.execute(query)
            return self.db.cur.fetchall()
        except Error as e:
            print(f"Error fetching records: {e}")
            return []

    def update_record(self, table_name, record_id, columns, values):
        """Update a record in the specified table"""
        if not columns or not values:
            return False
            
        set_clause = ', '.join([f"{col} = ?" for col in columns])
        query = f"UPDATE {table_name} SET {set_clause} WHERE id = ?"
        
        try:
            self.db.cur.execute(query, values + [record_id])
            self.db.con.commit()
            return True
        except Error as e:
            print(f"Error updating record: {e}")
            return False

    def delete_record(self, table_name, record_id):
        """Delete a record from the specified table"""
        query = f"DELETE FROM {table_name} WHERE id = ?"
        try:
            self.db.cur.execute(query, (record_id,))
            self.db.con.commit()
            return True
        except Error as e:
            print(f"Error deleting record: {e}")
            return False