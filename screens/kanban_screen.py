from textual.app import ComposeResult
from textual.widgets import Header, Footer, Input, ListView, ListItem, Label
from textual.containers import Vertical, Horizontal
from textual.screen import Screen
from screens.ticket_create import TicketCreated
from ticket_list_item import TicketListItem

class KanbanScreen(Screen):
    BINDINGS = [("q", "quit", "Quit"), ('b', 'back', 'Back to Projects'), ('n', 'new_ticket', 'New Task')]
    project_id = None
    project_name = ""
    project_description = ""
    tickets = list()

    def compose(self) -> ComposeResult:
        self.todo_list = ListView(id="todo_list")
        self.in_progress_list = ListView(id="in_progress_list")
        self.done_list = ListView(id="done_list")

        yield Header()
        with Horizontal(classes="kanban-row"):
            with Vertical(classes="kanban-col"):
                yield Label("To Do:")
                yield self.todo_list
            with Vertical(classes="kanban-col"):
                yield Label("In Progress:")
                yield self.in_progress_list
            with Vertical(classes="kanban-col"):
                yield Label("Done:")
                yield self.done_list
        yield Footer()

    def _on_mount(self, event):
        self.refresh_tickets()

    def action_new_ticket(self):
        input_name = Input(placeholder="Task Name...", id="new_ticket_name")
        input_description = Input(placeholder="Task Description...", id="new_ticket_description")
        self.mount(input_name)
        self.mount(input_description)
        input_name.focus()

    def create_ticket(self, name, description):
        from database import create_ticket
        create_ticket(name, description)
        self.refresh_projects()

    def refresh_tickets(self):
        from database import get_tickets_by_project
        self.tickets = get_tickets_by_project(self.project_id)
        self.create_lists()

    def create_lists(self):
        from models.ticket_statuses import TicketStatus
        todo_items = []
        in_progress_items = []
        done_items = []

        for ticket in self.tickets:
            list_item = TicketListItem(ticket[0], ticket[1], ticket[2], ticket[3])
            if ticket[3] == TicketStatus.TO_DO.value:
                todo_items.append(list_item)
            elif ticket[3] == TicketStatus.IN_PROGRESS.value:
                in_progress_items.append(list_item)
            elif ticket[3] == TicketStatus.DONE.value:
                done_items.append(list_item)

        self.todo_list.clear()
        self.todo_list.extend(todo_items)
        self.in_progress_list.clear()
        self.in_progress_list.extend(in_progress_items)
        self.done_list.clear()
        self.done_list.extend(done_items)

    def action_back(self):
        self.app.pop_screen()

    def action_new_ticket(self):
        from screens.ticket_create import TicketCreate
        self.app.push_screen(TicketCreate(project_id=self.project_id))

    def on_ticket_create_ticket_created(self, message: TicketCreated) -> None:
        self.refresh_tickets()

    def _on_screen_resume(self):
        self.refresh_tickets()

    def move_ticket(self, ticket_id: int, new_status: str):
        from database import update_ticket_status
        update_ticket_status(ticket_id, new_status)
        self.refresh_tickets()

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        from screens.ticket_screen import TicketScreen
        selected_ticket = event.item
        ticket_screen = TicketScreen()
        ticket_screen.ticket_id = selected_ticket.ticket_id
        ticket_screen.ticket_name = selected_ticket.ticket_name
        ticket_screen.ticket_description = selected_ticket.ticket_description
        ticket_screen.ticket_status = selected_ticket.ticket_status
        ticket_screen.project_id = self.project_id
        self.app.push_screen(ticket_screen)