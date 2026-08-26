from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input, ProgressBar, Button, Label, Static
from textual import on
from textual.screen import Screen
from getters.temperature import get_current_temp
from getters.clock import get_current_clock
import subprocess
import threading
from queue import Queue



class ConfigScreen(Screen):

    def compose(self) -> ComposeResult:

        yield Static("Configuration screen")
        with Horizontal():
            yield Input(placeholder="Stress time", id="stress_time")
            yield Input(placeholder="Cores to use: ", id="cores_to_use")
            yield Button("Start test", id="start_test_button")

    @on(Button.Pressed, "#start_test_button")
    def start_benchmark(self) -> None:

        self.cores_use = self.query_one("#cores_to_use", Input).value
        self.stress_time = self.query_one("#stress_time", Input).value 

        self.app.switch_screen(TestScreen(self.stress_time, self.cores_use))
    
    def on_mount(self) -> None:
        self.query_one("#stress_time", Input).styles.width = 20
        self.query_one("#cores_to_use", Input).styles.width = 20

class TestScreen(Screen):

    def __init__(self, stress_time, cores):
        super().__init__()
        self.stress_time = int(stress_time)
        self.cpu_cores = cores
        self.completion_percentage = 100 / self.stress_time
        self.completion = 0.0
        self.clock_history = []
        self.temp_history = []

    def compose(self) -> ComposeResult:

            yield Static("Benchmark phase")
            yield ProgressBar(total=100, id="completion_bar")
            yield Label("...", id="output")
            yield Button("Stop benchmark", id="stop_bnt", disabled=False)
            
    def on_mount(self):
        self.timer = self.set_interval(1, self.tick)
        self.stress_process = threading.Thread(target=self.stress_task, daemon=True)
        self.stress_process.start()

    def stress_task(self):
        self.process = subprocess.Popen(["stress-ng", "--cpu", self.cpu_cores, "--timeout", f"{self.stress_time}s"], stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL)

    async def tick(self):
        if self.completion >= 100:
            self.timer.stop()
            self.app.switch_screen(ResultScreen(self.temp_history, self.clock_history))
        else:
            self.completion += self.completion_percentage
            self.query_one("#completion_bar", ProgressBar).update(progress=float(self.completion))
            self.current_temp = get_current_temp()
            self.current_clock = get_current_clock()
            self.temp_history.append(self.current_temp)
            self.clock_history.append(self.current_clock)
            self.query_one("#output", Label).update(f"Current temp: {self.current_temp:.2f}C | Completion: {self.completion:.1f}%")

class ResultScreen(Screen):

    def __init__(self, temp_history, clock_history):
        super().__init__()
        self.temp_history = temp_history
        self.clock_history = clock_history

    def compose(self) -> ComposeResult:
        yield Static("Benchmark done! Here's the results:")
        yield Static(f"Max temperature: {max(self.temp_history)} | Max clock: {max(self.clock_history)}")
        yield Button("Exit", id="exit_program")

    @on(Button.Pressed, "#exit_program")
    def exitProgram(self):
        self.app.exit()

class TestApp1(App): 
    def on_mount(self):
        self.push_screen(ConfigScreen())  

TestApp1().run()