from textual.app import App
from mainScreen import MainScreen

class JosehApp(App):
    def on_mount(self) -> None:
        self.push_screen(MainScreen())