from textual.app import App
from database import init_if_needed
from screens.project_search import ProjectSearch

class TixApp(App):
    BINDINGS = [("q", "quit", "Quit")]
    CSS_PATH = "tix.tcss"

    def on_mount(self):
        self.push_screen(ProjectSearch())


if __name__ == "__main__":
    init_if_needed()
    app = TixApp()
    app.run()