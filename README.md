# AI Customer Support Ticket & Agent Workflow System

## Business Problem
A growing company receives many customer support messages about billing,
technical problems, account access, and general questions. This project
is a command-line program that creates a ticket for each customer message,
sorts it into the right category, gives it a priority, sends it to the
right specialized support agent, and keeps track of its progress until
it is resolved.

## Features
- Create tickets with a unique ID, customer name, message, category,
  priority, status, creation time, and notes.
- Four ticket types: Billing, Technical, Account, General.
- Four specialized agents that each handle tickets in their own way.
- Automatic routing of a ticket to the correct agent.
- Status and priority values are validated (no invalid values allowed).
- Search tickets by ID, and filter by category, priority, or status.
- Add internal notes to any ticket.
- Dashboard report showing ticket counts by status.
- Save/load all ticket data to `data/tickets.json`.
- Menu-driven CLI that does not crash on bad input.

## OOP Concepts Used
- **Inheritance**: `BillingTicket`, `TechnicalTicket`, `AccountTicket`,
  and `GeneralTicket` all inherit from `Ticket`. `BillingAgent`,
  `TechnicalAgent`, `AccountAgent`, and `GeneralSupportAgent` all
  inherit from `SupportAgent`.
- **Polymorphism**: `SupportDesk` calls `agent.handle_ticket(ticket)`
  without checking which agent type it is. Each agent class responds
  differently to the same method call.
- **Encapsulation**: `Ticket._status` and `Ticket._priority` can only be
  changed through `set_status()` and `set_priority()`, which reject
  invalid values.
- **Composition**: `SupportDesk` contains a list of `Ticket` objects and
  a dictionary of `SupportAgent` objects, and coordinates them.
- **Dunder methods**: `__str__` (readable ticket summary) and `__len__`
  (so `len(support_desk)` works).

## Project Structure
```
oop-ai-support-workflow-yourname/
|-- main.py
|-- support_desk.py
|-- models/
|   |-- __init__.py
|   |-- ticket.py
|   `-- agent.py
|-- services/
|   |-- __init__.py
|   |-- router.py
|   `-- storage.py
|-- data/
|   `-- tickets.json
|-- README.md
|-- requirements.txt
`-- .gitignore
```

## Routing Rules
A ticket is routed based on its category first, and its message text
as a backup:
- **Billing**: category is "Billing", or message contains "payment"/"refund"
- **Technical**: category is "Technical", or message contains "error"/"crash"
- **Account**: category is "Account", or message contains "login"/"password"
- **General**: everything else

## Setup
1. Make sure Python 3 is installed.
2. Clone this repository.
3. No external packages are required (see `requirements.txt`).

## Usage
```
python main.py
```
Then follow the on-screen menu to submit tickets, view them, search,
filter, update statuses, add notes, route tickets, and view the
dashboard.

## Test Cases
- Created one Billing, one Technical, one Account, and one General
  ticket, and confirmed each was routed to the correct agent.
- Tried an invalid status update (e.g. "Closed") and confirmed the
  ticket was not changed and a clear message was shown.
- Tried an invalid priority (e.g. "Critical") and confirmed the same.
- Searched for a ticket ID that does not exist and confirmed the
  program shows "Ticket not found" instead of crashing.
- Entered non-numeric text where a ticket ID was expected and
  confirmed the program shows a message instead of crashing.
- Deleted `data/tickets.json` and started the program again to confirm
  it starts with zero tickets instead of crashing.
- Emptied `data/tickets.json` (0 bytes) and confirmed the program still
  starts correctly.
- Restarted the program after creating tickets and confirmed the
  tickets were still there (loaded correctly from JSON).

## Future Improvements
- SLA deadlines with automatic escalation for overdue tickets.
- Agent workload limits and automatic reassignment.
- Customer satisfaction ratings after a ticket is resolved.
- Average resolution time and most-common-category reports.
- Optional AI-based ticket classification.
