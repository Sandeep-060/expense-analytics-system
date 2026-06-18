from database.connection import get_connection


def insert_expense(amount,category,description,expense_date):
  query="INSERT INTO expenses (amount, category, description, expense_date) VALUES (%s, %s, %s, %s)"
  conn=get_connection()
  rows_affected=execute_query(conn,query,params=(amount,category,description,expense_date))
  return  rows_affected

def get_all_expenses():
  conn=get_connection()
  query="""
      SELECT expense_id,amount,category,description,expense_date
      FROM expenses
      ORDER BY expense_date DESC,expense_id DESC
      """
  if conn:
    result = execute_query(conn, query)
    if not result:
      print("No Expenses Found")
      return []
    else:
      return result
    
def get_expense_by_id(expense_id):

    query = """
    SELECT
        expense_id,
        amount,
        category,
        description,
        expense_date
    FROM expenses
    WHERE expense_id = %s
    """
    conn = get_connection()
    result = execute_query(conn,query,(expense_id,))
    if result:
        return result[0]
    return None

def update_amount(expense_id, amount):

    query = """
    UPDATE expenses
    SET amount = %s
    WHERE expense_id = %s
    """
    conn = get_connection()
    return execute_query(conn,query,(amount, expense_id))

def update_category(expense_id, category):

    query = """
    UPDATE expenses
    SET category = %s
    WHERE expense_id = %s
    """
    conn = get_connection()
    return execute_query(conn,query,(category, expense_id))

def update_description(expense_id,description):

    query = """
    UPDATE expenses
    SET description = %s
    WHERE expense_id = %s
    """
    conn = get_connection()
    return execute_query(conn,query,(description, expense_id))

def update_date(expense_id,expense_date):

    query = """
    UPDATE expenses
    SET expense_date = %s
    WHERE expense_id = %s
    """
    conn = get_connection()
    return execute_query(conn,query,(expense_date, expense_id))

def update_full_expense(expense_id,amount,category,description,expense_date):

    query = """
    UPDATE expenses
    SET
        amount = %s,
        category = %s,
        description = %s,
        expense_date = %s
    WHERE expense_id = %s
    """
    conn = get_connection()
    return execute_query(
        conn,
        query,
        (
            amount,
            category,
            description,
            expense_date,
            expense_id
        )
    )

def delete_expense_by_id(expense_id):

    query = """
    DELETE FROM expenses
    WHERE expense_id=%s
    """
    conn = get_connection()
    rows_affected = execute_query(conn,query,(expense_id,))
    return rows_affected

def get_total_spending():

    query = """
    SELECT SUM(amount)
    FROM expenses
    """
    conn = get_connection()
    result = execute_query(conn,query)
    if result:
        return result[0][0]
    return 0

def get_category_wise_spending():

    query = """
    SELECT
        category,
        SUM(amount)
    FROM expenses
    GROUP BY category
    ORDER BY SUM(amount) DESC
    """
    conn = get_connection()
    result = execute_query(conn,query)
    return result

def get_monthly_spending():

    query = """
    SELECT
        TO_CHAR(expense_date, 'YYYY-MM') AS month,
        SUM(amount)
    FROM expenses
    GROUP BY month
    ORDER BY month
    """
    conn = get_connection()
    return execute_query(conn,query)

def get_highest_expense():

    query = """
    SELECT
        expense_id,
        amount,
        category,
        description,
        expense_date
    FROM expenses
    ORDER BY amount DESC
    LIMIT 1
    """
    conn = get_connection()
    result = execute_query(conn,query)
    if result:
        return result[0]
    return None

def get_lowest_expense():

    query = """
    SELECT
        expense_id,
        amount,
        category,
        description,
        expense_date
    FROM expenses
    ORDER BY amount ASC
    LIMIT 1
    """
    conn = get_connection()
    result = execute_query(conn,query)
    if result:
        return result[0]
    return None

def get_top_expenses(limit=10):

    query = """
    SELECT
        expense_id,
        amount,
        category,
        description,
        expense_date
    FROM expenses
    ORDER BY amount DESC
    LIMIT %s
    """
    conn = get_connection()
    return execute_query(conn,query,(limit,))

def get_category_frequency():

    query = """
    SELECT
        category,
        COUNT(*)
    FROM expenses
    GROUP BY category
    ORDER BY COUNT(*) DESC
    """
    conn = get_connection()
    return execute_query(conn,query)

def get_yearly_spending():

    query = """
    SELECT
        EXTRACT(YEAR FROM expense_date) AS year,
        SUM(amount)
    FROM expenses
    GROUP BY year
    ORDER BY year
    """
    conn = get_connection()
    return execute_query(conn,query)

def execute_query(connection, query, params=None) :
  cursor = None

  try:
    cursor = connection.cursor()
    cursor.execute(query, params)

    # INSERT, UPDATE, DELETE
    if query.strip().upper().startswith(('INSERT', 'UPDATE', 'DELETE')):
      connection.commit()
      return cursor.rowcount
    else:
      return cursor.fetchall()
  except Exception as e:
    # print(f"Error occured while running the query({query}), Error : {e}")
    if connection:
      connection.rollback()
    return None
  finally:
    if cursor:
      cursor.close()
    if connection:
      connection.close()

