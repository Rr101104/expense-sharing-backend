# Expense Sharing Application – Backend

This project is a simplified backend system similar to Splitwise.
It allows users to create groups, add shared expenses, track balances,
and settle dues.

## Features
- Create users and groups
- Add shared expenses
- Supports Equal, Exact, and Percentage splits
- Track who owes whom
- Settle dues between users

## Design Decisions
- Balances are calculated dynamically from expenses and settlements
- No permanent balance storage to avoid data inconsistency
- Integer-based calculations to avoid floating point errors
- Modular route and service structure for clarity

## Tech Stack
- Python
- Flask

## How to Run
pip install -r requirements.txt  
py app.py

## Testing
APIs were tested using Thunder Client/Postman by creating users,
groups, adding expenses with different split types, and settling balances.
