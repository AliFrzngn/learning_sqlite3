from classes import DataBaseConnection, TableManager

def get_column_info():
    """Get column information from user input"""
    columns = []
    print("\nEnter column information (press Enter with empty name to finish):")
    while True:
        name = input("Column name (or Enter to finish): ").strip()
        if not name:
            break
            
        while True:
            col_type = input(f"Type for {name} (INTEGER/TEXT/REAL/BLOB): ").strip().upper()
            if col_type in ['INTEGER', 'TEXT', 'REAL', 'BLOB']:
                break
            print("Invalid type! Please choose from INTEGER, TEXT, REAL, or BLOB")
        
        constraints = input(f"Constraints for {name} (e.g., PRIMARY KEY, NOT NULL, or Enter for none): ").strip()
        columns.append((name, col_type, constraints))
    
    return columns

def get_record_values(table_manager, table_name):
    """Get record values from user input based on table structure"""
    columns = []
    values = []
    
    # Get table structure
    table_info = table_manager.get_table_info(table_name)
    
    print("\nEnter record values:")
    for col in table_info:
        # SQLite PRAGMA table_info returns: (id, name, type, notnull, default_value, pk)
        col_name = col[1]
        col_type = col[2]
        
        # Skip auto-incrementing primary keys
        if col[5] == 1 and col_type == 'INTEGER':  # is primary key
            continue
            
        value = input(f"Enter value for {col_name} ({col_type}): ").strip()
        
        # Convert value to appropriate type
        if value:
            if col_type == 'INTEGER':
                value = int(value)
            elif col_type == 'REAL':
                value = float(value)
                
            columns.append(col_name)
            values.append(value)
    
    return columns, values

def main():
    # Create database connection
    db = DataBaseConnection("dynamic.db")
    table_manager = TableManager(db)
    
    while True:
        print("\nDatabase Operations:")
        print("1. Create new table")
        print("2. Insert record")
        print("3. View all records")
        print("4. Update record")
        print("5. Delete record")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == "1":
            table_name = input("Enter table name: ")
            columns = get_column_info()
            if columns:
                if table_manager.create_table(table_name, columns):
                    print(f"Table {table_name} created successfully!")
                else:
                    print(f"Error creating table {table_name}")
            else:
                print("No columns provided. Table creation cancelled.")
                
        elif choice == "2":
            table_name = input("Enter table name: ")
            if not table_manager.table_exists(table_name):
                print(f"Table {table_name} does not exist!")
                continue
                
            columns, values = get_record_values(table_manager, table_name)
            if table_manager.insert_record(table_name, columns, values):
                print("Record inserted successfully!")
        
        elif choice == "3":
            table_name = input("Enter table name: ")
            records = table_manager.get_all_records(table_name)
            if records:
                # Get column names
                table_info = table_manager.get_table_info(table_name)
                columns = [col[1] for col in table_info]
                
                # Print header
                print("\n" + " | ".join(columns))
                print("-" * (len(" | ".join(columns)) + 2))
                
                # Print records
                for record in records:
                    print(" | ".join(str(value) for value in record))
            else:
                print("No records found or table doesn't exist.")
        
        elif choice == "4":
            table_name = input("Enter table name: ")
            if not table_manager.table_exists(table_name):
                print(f"Table {table_name} does not exist!")
                continue
                
            record_id = input("Enter record ID to update: ")
            columns, values = get_record_values(table_manager, table_name)
            if table_manager.update_record(table_name, record_id, columns, values):
                print("Record updated successfully!")
        
        elif choice == "5":
            table_name = input("Enter table name: ")
            record_id = input("Enter record ID to delete: ")
            if table_manager.delete_record(table_name, record_id):
                print("Record deleted successfully!")
        
        elif choice == "6":
            break
        
        else:
            print("Invalid choice! Please try again.")
    
    db.close_db()
    print("\nDatabase connection closed.")

if __name__ == "__main__":
    main()