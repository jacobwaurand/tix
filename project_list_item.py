from textual.widgets import ListItem, Label

class ProjectListItem(ListItem):
    def __init__(self, project_id: int, project_name: str, project_description: str):
        super().__init__(Label(project_name))
        self.project_id = project_id
        self.project_name = project_name
        self.project_description = project_description

