# ticket.py
# This file defines the Ticket class (the base class) and its
# specialized child classes: BillingTicket, TechnicalTicket,
# AccountTicket, GeneralTicket.

import datetime

# These are the ONLY allowed values. This is how we protect
# (encapsulate) the ticket's status and priority.
ALLOWED_STATUSES = ["Open", "Assigned", "In Progress", "Resolved", "Escalated"]
ALLOWED_PRIORITIES = ["Low", "Medium", "High", "Urgent"]


class Ticket:
    """Base class for a support ticket. Every ticket type shares this data."""

    def __init__(self, ticket_id, customer_name, message, category, priority="Medium"):
        self.ticket_id = ticket_id
        self.customer_name = customer_name
        self.message = message
        self.category = category

        # The underscore in _status and _priority means "please don't
        # change this directly, use the set_status()/set_priority() methods".
        self._status = "Open"
        self._priority = "Medium"
        self.set_priority(priority)

        self.created_at = str(datetime.datetime.now())
        self.notes = []

    def set_status(self, new_status):
        """Change the status, but only if it is one of the allowed values."""
        if new_status in ALLOWED_STATUSES:
            self._status = new_status
            return True
        else:
            print(f"Invalid status '{new_status}'. Allowed values: {ALLOWED_STATUSES}")
            return False

    def get_status(self):
        return self._status

    def set_priority(self, new_priority):
        """Change the priority, but only if it is one of the allowed values."""
        if new_priority in ALLOWED_PRIORITIES:
            self._priority = new_priority
            return True
        else:
            print(f"Invalid priority '{new_priority}'. Allowed values: {ALLOWED_PRIORITIES}")
            return False

    def get_priority(self):
        return self._priority

    def add_note(self, note):
        self.notes.append(note)

    def to_dict(self):
        """Turn this ticket into a plain dictionary so it can be saved as JSON."""
        return {
            "ticket_id": self.ticket_id,
            "customer_name": self.customer_name,
            "message": self.message,
            "category": self.category,
            "priority": self._priority,
            "status": self._status,
            "created_at": self.created_at,
            "notes": self.notes,
            "type": self.__class__.__name__,
        }

    def __str__(self):
        # This runs automatically when you do print(ticket)
        return (f"[Ticket #{self.ticket_id}] {self.category} | "
                f"Priority: {self._priority} | Status: {self._status} | "
                f"Customer: {self.customer_name} | Message: {self.message}")


class BillingTicket(Ticket):
    """A ticket about payments, refunds, or invoices."""

    def __init__(self, ticket_id, customer_name, message, priority="Medium"):
        super().__init__(ticket_id, customer_name, message, "Billing", priority)

    def refund_check(self):
        """Extra behavior that only makes sense for billing tickets."""
        if "refund" in self.message.lower():
            return "This looks like a refund request. Check payment records first."
        return "No refund keyword found in this message."


class TechnicalTicket(Ticket):
    """A ticket about bugs, crashes, or errors."""

    def __init__(self, ticket_id, customer_name, message, priority="Medium"):
        super().__init__(ticket_id, customer_name, message, "Technical", priority)

    def suggest_fix(self):
        """Extra behavior that only makes sense for technical tickets."""
        text = self.message.lower()
        if "crash" in text or "error" in text:
            return "Ask the customer for a screenshot or the exact error message."
        return "General technical issue. Ask the customer for more details."


class AccountTicket(Ticket):
    """A ticket about login, password, or account access."""

    def __init__(self, ticket_id, customer_name, message, priority="Medium"):
        super().__init__(ticket_id, customer_name, message, "Account", priority)

    def security_check(self):
        """Extra behavior that only makes sense for account tickets."""
        text = self.message.lower()
        if "password" in text or "login" in text:
            return "Verify the customer's identity before resetting anything."
        return "No security-sensitive keyword found in this message."


class GeneralTicket(Ticket):
    """A ticket that does not fit any other category."""

    def __init__(self, ticket_id, customer_name, message, priority="Medium"):
        super().__init__(ticket_id, customer_name, message, "General", priority)

    def general_info(self):
        return "This is a general inquiry. Route it to general support."
