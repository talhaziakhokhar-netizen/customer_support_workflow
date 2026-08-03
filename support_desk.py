# support_desk.py
# This file defines the SupportDesk class.
# SupportDesk uses COMPOSITION: it CONTAINS a list of tickets and a
# set of agents, and coordinates the whole workflow between them.

from services.router import route_ticket
from services.storage import save_tickets, load_tickets
from models.ticket import BillingTicket, TechnicalTicket, AccountTicket, GeneralTicket
from models.agent import BillingAgent, TechnicalAgent, AccountAgent, GeneralSupportAgent


class SupportDesk:
    def __init__(self):
        self.tickets = load_tickets()          # list of Ticket objects
        self.next_id = len(self.tickets) + 1

        # Composition: the desk CONTAINS agent objects.
        self.agents = {
            "Billing": BillingAgent("Sara"),
            "Technical": TechnicalAgent("Ali"),
            "Account": AccountAgent("Hina"),
            "General": GeneralSupportAgent("Omar"),
        }

    def create_ticket(self, customer_name, message, category, priority="Medium"):
        ticket_id = self.next_id
        self.next_id += 1

        if category == "Billing":
            ticket = BillingTicket(ticket_id, customer_name, message, priority)
        elif category == "Technical":
            ticket = TechnicalTicket(ticket_id, customer_name, message, priority)
        elif category == "Account":
            ticket = AccountTicket(ticket_id, customer_name, message, priority)
        else:
            ticket = GeneralTicket(ticket_id, customer_name, message, priority)

        self.tickets.append(ticket)
        save_tickets(self.tickets)
        return ticket

    def route_ticket(self, ticket):
        """Find the right agent, then let that agent handle the ticket (polymorphism)."""
        agent = route_ticket(ticket, self.agents)
        result_message = agent.handle_ticket(ticket)
        save_tickets(self.tickets)
        return result_message

    def search_ticket(self, ticket_id):
        for ticket in self.tickets:
            if ticket.ticket_id == ticket_id:
                return ticket
        return None

    def filter_tickets(self, category=None, priority=None, status=None):
        results = []
        for ticket in self.tickets:
            if category is not None and ticket.category != category:
                continue
            if priority is not None and ticket.get_priority() != priority:
                continue
            if status is not None and ticket.get_status() != status:
                continue
            results.append(ticket)
        return results

    def dashboard(self):
        counts = {"Open": 0, "Assigned": 0, "In Progress": 0, "Resolved": 0, "Escalated": 0}
        for ticket in self.tickets:
            status = ticket.get_status()
            if status in counts:
                counts[status] += 1
        return counts

    def __len__(self):
        # This lets you write len(support_desk) in main.py
        return len(self.tickets)
