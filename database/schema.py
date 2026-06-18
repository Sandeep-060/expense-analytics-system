from connection import get_connection

# SQL Query
create_table_query = """
CREATE TABLE IF NOT EXISTS expenses (
    expense_id SERIAL PRIMARY KEY,
    amount DECIMAL(10,2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    description TEXT,
    expense_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

def create_expenses_table():
    connection = None
    cursor = None

    try:
        # Connect to database
        connection = get_connection()

        # Create cursor
        cursor = connection.cursor()

        # Execute SQL query
        cursor.execute(create_table_query)

        # Save changes permanently
        connection.commit()

        print("Expenses table created successfully!")

    except Exception as e:
        print(f"Error creating table: {e}")

        if connection:
            connection.rollback()

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


if __name__ == "__main__":
    create_expenses_table()