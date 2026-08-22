def decide_action(transactions):

    actions = []

    for transaction in transactions:

        risk_level = transaction["risk_level"]

        if risk_level == "HIGH":
            action = "Send urgent payment recovery message"

        elif risk_level == "MEDIUM":
            action = "Send payment reminder"

        else:
            action = "No action required"

        actions.append({
            "transaction_id": transaction["transaction_id"],
            "risk_level": risk_level,
            "action": action
        })

    return actions