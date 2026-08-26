from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input, ProgressBar, Button, Label, Static
from textual import on
from getters.temperature import get_current_temp
from getters.clock import get_current_clock
import subprocess
import threading
from queue import Queue

class TestApp1(App):

    def __init__(self):
        super().__init__()
        self.current_screen = "config"
        self.results = None

    def compose(self) -> ComposeResult:

        if self.current_screen == "config":
            yield Static("Configuration screen")
            with Horizontal():
                yield Input(placeholder="Stress time", id="stress_time")
                yield Input(placeholder="Cores to use: ", id="cores_to_use")
                yield Button("Start test", id="start_test_button")

        elif self.current_screen == "test":
            yield Static("Benchmark phase")
            yield ProgressBar(total=100, id="completion_bar")
            yield Label("...", id="output")
            yield Button("Stop benchmark", id="stop_bnt", disabled=False)
            self.completion_percentage = 100 / self.stress_time
            self.completion = 0
            self.timer = self.set_interval(1, self.tick)
            self.clock_history = []
            self.temp_history = []
            self.stress_process = threading.Thread(target=self.stress_task, daemon=True)
            self.stress_process.start()

        elif self.current_screen == "result":
            yield Static("Benchmark done! Here's the results:")
            yield Static(f"Max temperature: {max(self.temp_history)} | Max clock: {max(self.clock_history)}")
            yield Button("Exit", id="exit_program")

    @on(Button.Pressed, "#start_test_button")
    async def benchmark_screen(self) -> None:
        self.current_screen = "test"
        await self.recompose()

    def on_input_submitted(self, event: Input.Submitted):
        if event.input.id == "stress_time":
            self.stress_time = int(event.value)
        elif event.input.id == "cores_to_use":
            self.cores_use = event.value

    @on(Button.Pressed, "#stop_bnt")
    def stop_benchmark(self):
        self.process.terminate()
        self.timer.stop()
        self.timer.stop()
        self.exit()

    @on(Button.Pressed, "#exit_program")
    def exit_program(self):
        self.exit()

    async def tick(self):
        if self.completion >= 100:
            self.timer.stop()
            self.current_screen = "result"
            await self.recompose()
            return
        else:
            self.completion += self.completion_percentage
            self.query_one("#completion_bar", ProgressBar).update(progress=float(self.completion))
            self.current_temp = get_current_temp()
            self.current_clock = get_current_clock()
            self.temp_history.append(self.current_temp)
            self.clock_history.append(self.current_clock)
            self.query_one("#output", Label).update(f"Current temp: {self.current_temp:.2f}C | Completion: {self.completion:.1f}%")

    def stress_task(self):
        self.process = subprocess.Popen(["stress-ng", "--cpu", self.cores_use, "--timeout", f"{self.stress_time}s"])

    
    def on_mount(self) -> None:
        self.query_one("#stress_time", Input).styles.width = 20
        self.query_one("#cores_to_use", Input).styles.width = 20

TestApp1().run()