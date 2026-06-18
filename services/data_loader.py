import pandas as pd
from database.connection import get_connection
import warnings

warnings.filterwarnings(
    "ignore",
    message="pandas only supports SQLAlchemy connectable"
)

def load_expenses_dataframe():

    conn = get_connection()
    query = """
    SELECT
        expense_id,
        amount,
        category,
        description,
        expense_date
    FROM expenses
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df
