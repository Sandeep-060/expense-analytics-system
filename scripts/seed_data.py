from random import choice
from random import randint
from datetime import date
from datetime import timedelta

from database.expense_db import insert_expense


categories = {
    "Food": [
        "Lunch",
        "Dinner",
        "Breakfast",
        "Restaurant Visit",
        "Coffee"
    ],

    "Travel": [
        "Bus Ticket",
        "Train Ticket",
        "Auto Fare",
        "Cab Ride",
        "Petrol"
    ],

    "Shopping": [
        "Clothes",
        "Shoes",
        "Books",
        "Electronics",
        "Accessories"
    ],

    "Entertainment": [
        "Movie",
        "Netflix Subscription",
        "Gaming",
        "Concert",
        "Theme Park"
    ],

    "Healthcare": [
        "Doctor Visit",
        "Medicine",
        "Medical Test",
        "Dental Checkup",
        "Health Insurance"
    ],

    "Bills": [
        "Electricity Bill",
        "Internet Bill",
        "Water Bill",
        "Mobile Recharge",
        "Gas Bill"
    ],

    "Other": [
        "Gift",
        "Donation",
        "Misc Expense",
        "Emergency Expense",
        "Stationery"
    ]
}


def generate_random_date():

    start_date = date(2022, 1, 1)
    end_date = date(2026, 6, 18)
    total_days = (end_date - start_date).days
    random_days = randint(0,total_days)
    return (start_date +timedelta(days=random_days))

def seed_expenses():
    for _ in range(150):
        category = choice(list(categories.keys()))
        description = choice(categories[category])
        amount = randint(50,5000)
        expense_date = (generate_random_date())
        insert_expense(amount,category,description,expense_date)
    print("150 Expenses Added Successfully")


if __name__ == "__main__":
    seed_expenses()