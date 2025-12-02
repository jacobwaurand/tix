from textual.widgets import ListItem, Label

class TicketListItem(ListItem):
    def __init__(self, ticket_id: int, ticket_name: str, ticket_description: str, ticket_status: int):
        super().__init__(Label(ticket_name))
        self.ticket_id = ticket_id
        self.ticket_name = ticket_name
        self.ticket_description = ticket_description
        self.ticket_status = ticket_status

