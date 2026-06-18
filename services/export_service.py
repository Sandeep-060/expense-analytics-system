import os

from services.data_loader import (
    load_expenses_dataframe
)

def export_csv():

    df = load_expenses_dataframe()

    os.makedirs(
        "exports",
        exist_ok=True
    )

    file_path = (
        "exports/expenses.csv"
    )

    df.to_csv(
        file_path,
        index=False
    )

    return file_path