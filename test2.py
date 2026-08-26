from textual.app import App, ComposeResult
from textual.widgets import Input, ProgressBar, Button, Label
from textual import on
from getters.temperature import get_current_temp
import subprocess
import threading
from queue import Queue

class MyApp(App):

    def compose(self) -> ComposeResult:
        yield Label("Current status: Not running", id="status")
        yield Input(placeholder="Benchmark time: ", id="bench_time")
        yield Button("Click here to start the benchmark", id="start_bnt")
        yield ProgressBar(total=100, id="bar")
        yield Label("...", id="output")
        yield Button("Stop benchmark", id="stop_bnt", disabled=True)

    def on_input_submitted(self, event: Input.Submitted):
        if event.input.id == "bench_time":
            self.stress_time = int(event.value)
            

    @on(Button.Pressed, "#start_bnt")
    def abla(self):
        self.query_one("#status", Label).update("RUNNING")
        self.start_bnt = self.query_one("#start_bnt", Button)
        self.start_bnt.disabled = True
        self.stop_bnt = self.query_one("#stop_bnt", Button)
        self.stop_bnt.disabled = False
        self.bench_time_input = self.query_one("#bench_time", Input)
        self.bench_time_input.disabled = True
        self.completion_percentage = self.stress_time / 100
        self.completion = 0
        self.timer = self.set_interval(1, self.tick)
        self.times_ran = 0
        self.stress_process = threading.Thread(target=self.stress_task, daemon=True)
        self.stress_process.start()

    @on(Button.Pressed, "#stop_bnt")
    def stop_benchmark(self):
        self.process.terminate()
        self.timer.stop()
        self.timer.stop()
        self.exit()

    def tick(self):
        self.completion += self.completion_percentage
        self.query_one("#bar", ProgressBar).update(progress=float(self.completion))
        self.current_temp = get_current_temp()
        self.query_one("#output", Label).update(f"Current temp: {self.current_temp:.2f}C | Completion: {self.completion:.1f}%")

    def stress_task(self):
        self.process = subprocess.Popen(["stress-ng", "--cpu", "4", "--timeout", f"{self.stress_time}s"])


MyApp().run()