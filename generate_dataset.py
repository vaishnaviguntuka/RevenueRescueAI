import pandas as pd
import random

# Number of transactions
N = 100000

# Customer names
names = [
    "Aarav", "Priya", "Rohan", "Ananya", "Vikram",
    "Neha", "Kiran", "Rahul", "Sneha", "Arjun",
    "Meera", "Aditya", "Ishita", "Karthik", "Pooja",
    "Riya", "Varun", "Nikhil", "Aisha", "Sanjay",
    "Divya", "Manish", "Kavya", "Rakesh", "Shreya"
]

data = []

for i in range(1, N + 1):

    # Transaction ID
    transaction_id = f"T{i:06d}"

    # Random customer
    customer_name = random.choice(names)

    # Transaction amount
    amount = random.randint(500, 25000)

    # Random status
    status = random.choices(
        ["failed", "pending", "overdue", "completed"],
        weights=[20, 15, 15, 50]
    )[0]

    # Default values
    days_overdue = 0
    payment_failure = 0
    checkout_abandoned = 0

    # Failed payment
    if status == "failed":
        payment_failure = 1

    # Pending payment / checkout abandonment
    elif status == "pending":
        checkout_abandoned = 1

    # Overdue payment
    elif status == "overdue":
        days_overdue = random.randint(1, 60)

    # Add transaction
    data.append([
        transaction_id,
        customer_name,
        amount,
        status,
        days_overdue,
        payment_failure,
        checkout_abandoned
    ])


# Create DataFrame
df = pd.DataFrame(data, columns=[
    "transaction_id",
    "customer_name",
    "amount",
    "status",
    "days_overdue",
    "payment_failure",
    "checkout_abandoned"
])

# Save inside your existing data folder
df.to_csv("data/transactions.csv", index=False)

print("Dataset generated successfully!")
print("Total transactions:", len(df))
print("Columns:", list(df.columns))
print("File saved to: data/transactions.csv")