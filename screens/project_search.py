from textual.app import ComposeResult
from textual.widgets import Header, Footer, Input, ListView, ListItem, Label
from textual.containers import Vertical
from textual.screen import Screen
from textual import events
from project_list_item import ProjectListItem

class ProjectSearch(Screen):
    BINDINGS = [("q", "quit", "Quit"), ('n', 'new_project', 'New Project')]
    projects = list()

    def compose(self) -> ComposeResult:
        self.project_input = Input(placeholder="Search Projects...", id="project_search")
        self.project_list = ListView(id="project_list")
        yield Header()
        with Vertical(classes="container"):
            yield self.project_input
            yield self.project_list
        yield Footer()

    def _on_mount(self, event):
        self.refresh_projects()

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id != "project_search":
            return
        
        search_term = event.value
        filtered_projects = [p for p in self.projects if search_term.lower() in p[1].lower()]
        list_items = []
        for project in filtered_projects:
            list_items.append(ProjectListItem(project[0], project[1], project[2]))
        
        if not list_items:
            list_items.append(ListItem(Label("No projects found.")))
        self.project_list.clear()
        self.project_list.extend(list_items)
        

    def action_new_project(self):
        input_name = Input(placeholder="Project Name...", id="new_project_name")
        input_description = Input(placeholder="Project Description...", id="new_project_description")
        self.mount(input_name)
        self.mount(input_description)
        input_name.focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "project_search":
            # Select the first item in the list
            if self.project_list.children:
                self.project_list.children[0]._on_click(events.Click)
        elif event.input.id == "new_project_description":
            new_project_description = event.value
            new_project_name = self.query_one("#new_project_name").value
            self.create_project(new_project_name, new_project_description)
            event.input.remove()
            self.query_one("#new_project_name").remove()

    def create_project(self, name, description):
        from database import create_project
        create_project(name, description)
        self.refresh_projects()

    def refresh_projects(self):
        from database import get_projects
        self.projects = get_projects()
        list_items = []
        for project in self.projects:
            list_items.append(ProjectListItem(project[0], project[1], project[2]))
        self.project_list.clear()
        self.project_list.extend(list_items)

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        from screens.kanban_screen import KanbanScreen
        selected_project = event.item
        kanban_screen = KanbanScreen()
        kanban_screen.project_id = selected_project.project_id
        kanban_screen.project_name = selected_project.project_name
        kanban_screen.project_description = selected_project.project_description
        self.app.push_screen(kanban_screen)