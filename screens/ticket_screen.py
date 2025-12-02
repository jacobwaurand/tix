from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Vertical, Horizontal
from textual.widgets import Header, Footer, Label, Rule, Input, Select
from models.ticket_statuses import TicketStatus

class TicketScreen(Screen):
    ticket_id = None
    ticket_name = ""
    ticket_description = ""
    ticket_status = None
    project_id = None
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("b", "back", "Back to Kanban"),
        ("t", "edit_title", "Edit Title"),
        ("m", "edit_status", "Edit Status"),
        ("d", "edit_description", "Edit Description")
    ]

    def compose(self) -> ComposeResult:
        self.title_label = Label(f"{self.ticket_name}", id="title_label", classes="text-bold w-50")
        # hidden inputs should not be focusable by default to avoid stealing focus on mount
        self.title_edit = Input(value=self.ticket_name, id="title_edit", classes="d-none w-50", disabled=True)

        self.description_label = Label(f"{self.ticket_description}", id="description_label")
        self.description_edit = Input(value=self.ticket_description, id="description_edit", classes="d-none", disabled=True)

        self.status_select = Select(
            options=[(str(status), status.value) for status in TicketStatus],
            value=self.ticket_status,
            classes="w-50"
        )

        yield Header()
        with Vertical(classes="ticket-container"):
            with Horizontal(classes="ticket-header"):
                yield self.title_label
                yield self.title_edit
                yield self.status_select
            yield Rule()
            yield self.description_label
            yield self.description_edit
        yield Footer()

    def action_back(self):
        self.app.pop_screen()

    def action_edit_title(self):
        self.title_label.add_class("d-none")
        self.title_edit.disabled = False
        self.title_edit.remove_class("d-none")
        self.title_edit.focus()

    def action_edit_description(self):
        self.description_label.add_class("d-none")
        self.description_edit.disabled = False
        self.description_edit.remove_class("d-none")
        self.description_edit.focus()

    def action_edit_status(self):
        self.status_select.focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        from database import update_ticket_title, update_ticket_description
        if event.input.id == "title_edit":
            new_title = event.value
            self.title_label.update(new_title)
            self.title_edit.disabled = True
            self.title_edit.add_class("d-none")
            self.title_label.remove_class("d-none")
            update_ticket_title(self.ticket_id, new_title)
        elif event.input.id == "description_edit":
            new_description = event.value
            self.description_label.update(new_description)
            self.description_edit.disabled = True
            self.description_edit.add_class("d-none")
            self.description_label.remove_class("d-none")
            update_ticket_description(self.ticket_id, new_description)

    def on_select_changed(self, event: Select.Changed) -> None:
        from database import update_ticket_status
        if event.select is self.status_select:
            new_status = event.value
            update_ticket_status(self.ticket_id, new_status)