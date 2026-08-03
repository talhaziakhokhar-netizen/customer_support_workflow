# storage.py
# This file saves ticket data to a JSON file, and loads it back when
# the program starts. It must not crash if the file is missing or empty.

import json
import os
from models.ticket import BillingTicket, TechnicalTicket, AccountTicket, GeneralTicket


def save_tickets(tickets, filename="data/tickets.json"):
    """Save a list of Ticket objects to a JSON file."""
    data = []
    for ticket in tickets:
        data.append(ticket.to_dict())

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_tickets(filename="data/tickets.json"):
    """
    Load tickets from a JSON file and rebuild them as real Ticket objects.
    If the file is missing, empty, or broken, return an empty list
    instead of crashing the program.
    """
    if not os.path.exists(filename):
        return []

    with open(filename, "r") as file:
        content = file.read().strip()

    if content == "":
        return []

    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        print("Warning: tickets.json is not valid JSON. Starting with no tickets.")
        return []

    tickets = []
    for item in data:
        ticket_type = item.get("type", "GeneralTicket")

        if ticket_type == "BillingTicket":
            ticket = BillingTicket(item["ticket_id"], item["customer_name"], item["message"], item["priority"])
        elif ticket_type == "TechnicalTicket":
            ticket = TechnicalTicket(item["ticket_id"], item["customer_name"], item["message"], item["priority"])
        elif ticket_type == "AccountTicket":
            ticket = AccountTicket(item["ticket_id"], item["customer_name"], item["message"], item["priority"])
        else:
            ticket = GeneralTicket(item["ticket_id"], item["customer_name"], item["message"], item["priority"])

        ticket.set_status(item["status"])
        ticket.created_at = item["created_at"]
        ticket.notes = item["notes"]
        tickets.append(ticket)

    return tickets
