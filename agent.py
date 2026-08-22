import pandas as pd

from risk_engine import calculate_risk
from recovery import get_recovery_action
from actions import execute_action


def run_agent():

    # Load transaction data using Pandas
    df = pd.read_csv("data/transactions.csv")

    total_transactions = len(df)
    high_risk_count = 0
    medium_risk_count = 0
    total_revenue_at_risk = 0

    # Go through every transaction
    for _, transaction in df.iterrows():

        # Step 1: Detect risk
        risk_level = calculate_risk(transaction)

        # Step 2: Decide recovery action
        action = get_recovery_action(transaction, risk_level)

        # Count risky transactions
        if risk_level == "HIGH":
            high_risk_count += 1
            total_revenue_at_risk += transaction["amount"]

        elif risk_level == "MEDIUM":
            medium_risk_count += 1
            total_revenue_at_risk += transaction["amount"]

        # Step 3: Execute action
        print(f"\nTransaction ID: {transaction['transaction_id']}")
        print(f"Risk Level: {risk_level}")

        execute_action(transaction, action)

    # Final Summary
    print("\n===== RECOVERY SUMMARY =====")
    print(f"Total Transactions: {total_transactions}")
    print(f"High Risk Transactions: {high_risk_count}")
    print(f"Medium Risk Transactions: {medium_risk_count}")
    print(f"Total Revenue at Risk: ₹{total_revenue_at_risk}")


run_agent()