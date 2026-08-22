import pandas as pd

# Load dataset
df = pd.read_csv("data/transactions.csv")

# Create risk level
def calculate_risk(row):

    if row["status"] == "failed" and row["payment_failure"] == 1:
        return "High"

    elif row["status"] == "overdue" and row["days_overdue"] >= 15:
        return "High"

    elif row["status"] == "pending" and row["checkout_abandoned"] == 1:
        return "Medium"

    elif row["status"] == "overdue":
        return "Medium"

    else:
        return "Low"


df["risk_level"] = df.apply(calculate_risk, axis=1)


# Calculate summary
total_transactions = len(df)

high_risk = len(df[df["risk_level"] == "High"])

medium_risk = len(df[df["risk_level"] == "Medium"])

# Revenue at risk
high_revenue = df.loc[
    df["risk_level"] == "High",
    "amount"
].sum()

medium_revenue = df.loc[
    df["risk_level"] == "Medium",
    "amount"
].sum()

total_revenue_at_risk = high_revenue + medium_revenue


# Display results
print("-----------------------------------")
print("      REVENUE RESCUE AI")
print("-----------------------------------")

print(f"Total Transactions: {total_transactions}")
print(f"High Risk Transactions: {high_risk}")
print(f"Medium Risk Transactions: {medium_risk}")
print(f"Total Revenue at Risk: ₹{total_revenue_at_risk:,}")

print("-----------------------------------")