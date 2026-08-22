def execute_action(action):

    if action == "Send urgent payment recovery message":
        return "URGENT recovery message queued"

    elif action == "Send payment reminder":
        return "Payment reminder queued"

    elif action == "No action required":
        return "No action taken"

    else:
        return "Action blocked for safety"