import pandas as pd
from risk_engine import detect_risk
from recovery import decide_action
from actions import execute_action


def main():

    print("RevenueRescueAI")
    print("================")

    # Load transaction data
    df = pd.read_csv("data/transactions.csv")

    print(f"Loaded {len(df)} transactions.")

    # Detect revenue at risk
    risky_transactions = detect_risk(df)

    print(f"Transactions at risk: {len(risky_transactions)}")

    # Calculate total revenue at risk
    revenue_at_risk = sum(
        float(transaction["amount"])
        for transaction in risky_transactions
    )

    # Decide recovery actions
    actions = decide_action(risky_transactions)

    print(f"Recovery actions generated: {len(actions)}")

    # Create a quick lookup for transaction amounts
    amount_lookup = {
        transaction["transaction_id"]: transaction["amount"]
        for transaction in risky_transactions
    }

    # Execute safe actions
    results = []

    for action in actions:

        execution_result = execute_action(action["action"])

        results.append({
            "transaction_id": action["transaction_id"],
            "risk_level": action["risk_level"],
            "amount": amount_lookup[action["transaction_id"]],
            "action": action["action"],
            "result": execution_result
        })

    # Create recovery report
    report = pd.DataFrame(results)

    # Save report
    report.to_csv("recovery_report.csv", index=False)

    # Risk counts
    high_risk = len(report[report["risk_level"] == "HIGH"])
    medium_risk = len(report[report["risk_level"] == "MEDIUM"])

    # Revenue by risk level
    high_revenue = report.loc[
        report["risk_level"] == "HIGH", "amount"
    ].sum()

    medium_revenue = report.loc[
        report["risk_level"] == "MEDIUM", "amount"
    ].sum()

    print("\nRecovery Summary")
    print("================")
    print(f"High risk transactions: {high_risk}")
    print(f"Medium risk transactions: {medium_risk}")
    print(f"Total recovery actions: {len(report)}")

    print(f"\nTotal revenue at risk: ₹{revenue_at_risk:,.2f}")
    print(f"High-risk revenue: ₹{high_revenue:,.2f}")
    print(f"Medium-risk revenue: ₹{medium_revenue:,.2f}")

    print("\nRecovery report saved to:")
    print("recovery_report.csv")


if __name__ == "__main__":
    main()