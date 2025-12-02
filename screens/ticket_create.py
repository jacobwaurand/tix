from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Header, Footer, Input
from textual.message import Message

class TicketCreated(Message):
    """Posted when a ticket is created."""
    pass

class TicketCreate(Screen):
    BINDINGS = [("q", "quit", "Quit"), ("escape", "back", "Back to Kanban")]

    def __init__(self, project_id: int):
        super().__init__()
        self.project_id = project_id

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(classes="container"):
            self.input_name = Input(placeholder="Task Name...", id="new_ticket_name")
            self.input_description = Input(placeholder="Task Description...", id="new_ticket_description")
            yield self.input_name
            yield self.input_description
        yield Footer()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "new_ticket_description":
            new_ticket_description = event.value
            new_ticket_name = self.input_name.value
            self.create_ticket(new_ticket_name, new_ticket_description)
    
    def create_ticket(self, name, description):
        from database import create_ticket
        create_ticket(name, description, self.project_id)
        self.post_message(TicketCreated())
        self.app.pop_screen()