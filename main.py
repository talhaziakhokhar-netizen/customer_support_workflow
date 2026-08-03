# main.py
# This is the command-line interface (CLI) menu for the support system.

from support_desk import SupportDesk
from services.storage import save_tickets

VALID_CATEGORIES = ["Billing", "Technical", "Account", "General"]
VALID_PRIORITIES = ["Low", "Medium", "High", "Urgent"]


def show_menu():
    print("\n===== AI Customer Support Desk =====")
    print("1. Submit a new ticket")
    print("2. View all tickets")
    print("3. Search ticket by ID")
    print("4. Filter tickets")
    print("5. Update ticket status")
    print("6. Add a note to a ticket")
    print("7. Route a ticket to an agent")
    print("8. View dashboard report")
    print("9. Exit")


def get_ticket_id_input(prompt_text):
    """Safely read a whole number from the user, without crashing on bad input."""
    text = input(prompt_text)
    if text.isdigit():
        return int(text)
    else:
        print("Please enter a valid number.")
        return None


def main():
    desk = SupportDesk()

    while True:
        show_menu()
        choice = input("Choose an option (1-9): ")

        if choice == "1":
            customer_name = input("Customer name: ")
            message = input("Describe the issue: ")

            print("Categories:", VALID_CATEGORIES)
            category = input("Category: ")
            if category not in VALID_CATEGORIES:
                print("Unknown category, using 'General' instead.")
                category = "General"

            print("Priorities:", VALID_PRIORITIES)
            priority = input("Priority: ")
            if priority not in VALID_PRIORITIES:
                print("Unknown priority, using 'Medium' instead.")
                priority = "Medium"

            ticket = desk.create_ticket(customer_name, message, category, priority)
            print("Ticket created:")
            print(ticket)

        elif choice == "2":
            if len(desk) == 0:
                print("No tickets yet.")
            else:
                for ticket in desk.tickets:
                    print(ticket)

        elif choice == "3":
            ticket_id = get_ticket_id_input("Enter ticket ID: ")
            if ticket_id is not None:
                ticket = desk.search_ticket(ticket_id)
                if ticket is None:
                    print("Ticket not found.")
                else:
                    print(ticket)

        elif choice == "4":
            category = input("Filter by category (leave empty to skip): ")
            priority = input("Filter by priority (leave empty to skip): ")
            status = input("Filter by status (leave empty to skip): ")
            category = category if category != "" else None
            priority = priority if priority != "" else None
            status = status if status != "" else None

            results = desk.filter_tickets(category, priority, status)
            if len(results) == 0:
                print("No matching tickets.")
            else:
                for ticket in results:
                    print(ticket)

        elif choice == "5":
            ticket_id = get_ticket_id_input("Enter ticket ID: ")
            if ticket_id is not None:
                ticket = desk.search_ticket(ticket_id)
                if ticket is None:
                    print("Ticket not found.")
                else:
                    print("Allowed statuses: Open, Assigned, In Progress, Resolved, Escalated")
                    new_status = input("New status: ")
                    changed = ticket.set_status(new_status)
                    if changed:
                        save_tickets(desk.tickets)
                        print("Status updated.")

        elif choice == "6":
            ticket_id = get_ticket_id_input("Enter ticket ID: ")
            if ticket_id is not None:
                ticket = desk.search_ticket(ticket_id)
                if ticket is None:
                    print("Ticket not found.")
                else:
                    note = input("Note: ")
                    ticket.add_note(note)
                    save_tickets(desk.tickets)
                    print("Note added.")

        elif choice == "7":
            ticket_id = get_ticket_id_input("Enter ticket ID: ")
            if ticket_id is not None:
                ticket = desk.search_ticket(ticket_id)
                if ticket is None:
                    print("Ticket not found.")
                else:
                    result = desk.route_ticket(ticket)
                    print(result)

        elif choice == "8":
            counts = desk.dashboard()
            print("\n--- Dashboard ---")
            for status in counts:
                print(f"{status}: {counts[status]}")

        elif choice == "9":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
