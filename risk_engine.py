def calculate_risk(transaction):

    status = str(transaction["status"]).lower()
    days_overdue = int(transaction["days_overdue"])
    abandoned = int(transaction["checkout_abandoned"])

    # HIGH RISK
    # Overdue for more than 20 days
    if status == "overdue" and days_overdue > 20:
        return "HIGH"

    # MEDIUM RISK
    # Failed payment
    if status == "failed":
        return "MEDIUM"

    # Abandoned checkout
    if abandoned == 1:
        return "MEDIUM"

    # Other overdue payments
    if status == "overdue":
        return "MEDIUM"

    # LOW RISK
    return "LOW"


def detect_risk(df):

    risky_transactions = []

    for index, transaction in df.iterrows():

        risk_level = calculate_risk(transaction)

        if risk_level in ["HIGH", "MEDIUM"]:

            transaction["risk_level"] = risk_level

            risky_transactions.append(transaction)

    return risky_transactions