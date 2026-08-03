# router.py
# This file decides which agent should receive a new ticket.


def route_ticket(ticket, agents):
    """
    Look at the ticket's category (and its message, as a backup),
    and return the right agent object.

    'agents' is a dictionary like:
    {"Billing": billing_agent, "Technical": technical_agent, ...}
    """
    category = ticket.category
    text = ticket.message.lower()

    if category == "Billing" or "payment" in text or "refund" in text:
        return agents["Billing"]
    elif category == "Technical" or "error" in text or "crash" in text:
        return agents["Technical"]
    elif category == "Account" or "login" in text or "password" in text:
        return agents["Account"]
    else:
        return agents["General"]
