# agent.py
# This file defines the SupportAgent class (the base class) and
# specialized agent child classes: BillingAgent, TechnicalAgent,
# AccountAgent, GeneralSupportAgent.


class SupportAgent:
    """Base class for a support agent."""

    def __init__(self, name):
        self.name = name
        self.specialty = "General"

    def handle_ticket(self, ticket):
        """
        Default behavior. Child classes OVERRIDE this method so that
        calling agent.handle_ticket(ticket) does something different
        depending on which type of agent it is. This is polymorphism.
        """
        ticket.set_status("Assigned")
        ticket.add_note(f"Handled by {self.name} ({self.specialty} agent).")
        return f"{self.name} is looking into ticket #{ticket.ticket_id}."


class BillingAgent(SupportAgent):
    def __init__(self, name):
        super().__init__(name)
        self.specialty = "Billing"

    def handle_ticket(self, ticket):
        ticket.set_status("In Progress")
        ticket.add_note(f"Billing agent {self.name} is reviewing payment details.")
        return f"{self.name} (Billing) is checking payment/refund records for ticket #{ticket.ticket_id}."


class TechnicalAgent(SupportAgent):
    def __init__(self, name):
        super().__init__(name)
        self.specialty = "Technical"

    def handle_ticket(self, ticket):
        ticket.set_status("In Progress")
        ticket.add_note(f"Technical agent {self.name} is debugging the issue.")
        return f"{self.name} (Technical) is investigating the error/crash for ticket #{ticket.ticket_id}."


class AccountAgent(SupportAgent):
    def __init__(self, name):
        super().__init__(name)
        self.specialty = "Account"

    def handle_ticket(self, ticket):
        ticket.set_status("In Progress")
        ticket.add_note(f"Account agent {self.name} is verifying identity before making changes.")
        return f"{self.name} (Account) is verifying login/security details for ticket #{ticket.ticket_id}."


class GeneralSupportAgent(SupportAgent):
    def __init__(self, name):
        super().__init__(name)
        self.specialty = "General"

    def handle_ticket(self, ticket):
        ticket.set_status("In Progress")
        ticket.add_note(f"General agent {self.name} is reviewing the request.")
        return f"{self.name} (General) is reviewing ticket #{ticket.ticket_id}."
