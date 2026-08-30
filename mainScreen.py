from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Button, Static, Header
from textual import on
from textual.screen import Screen
from modules.cpu_thermal.cpu_screen import ConfigScreen

class MainScreen(Screen):

    def compose(self) -> ComposeResult:

        yield Header()
        with Horizontal():
            yield Button("CPU Thermal Throttle", id="cpu_test_button")

    def on_mount(self) -> None:
        self.title = "Main Screen"
        self.sub_title = "Select a test to begin"

    @on(Button.Pressed, "#cpu_test_button")
    def start_cpu_thermal_module(self):
        self.app.push_screen(ConfigScreen())