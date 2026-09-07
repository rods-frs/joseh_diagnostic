from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.widgets import Input, ProgressBar, Button, Label, Static, Header
from textual import on
from textual.screen import Screen
import logging
from modules.cpu_thermal.cpu_tester import cpuTester
import psutil
from textual_plotext import PlotextPlot

tester_logger = logging.getLogger("thScreen")

class StartScreen(Screen):

    def compose(self) -> ComposeResult:

        yield Header()
        yield Static("CPU Stress test to check if your CPU is experiencing an thermal throttle event.")
        with Horizontal():
            yield Button("Start test", id="start_test_button")
            yield Button("Custom test", id="custom_test_button")
            yield Button("Go back", id="go_back_button")

    @on(Button.Pressed, "#start_test_button")
    def start_benchmark(self):
        logical_cores = psutil.cpu_count(logical=True)
        self.app.switch_screen(TestScreen(240, logical_cores))

    @on(Button.Pressed, "#custom_test_button")
    def custom_test(self):
        self.app.push_screen(ConfigScreen())

    @on(Button.Pressed, "#go_back_button")
    def go_back(self):
        self.app.pop_screen()

class ConfigScreen(Screen):

    def compose(self) -> ComposeResult:

        tester_logger.debug("Composing configuration screen")
        yield Header()
        with Horizontal():
            yield Input(placeholder="Custom stress time", id="stress_time")
            yield Input(placeholder="Custom core count", id="cores_to_use")
            yield Button("Start test", id="start_test_button")
        yield Button("Go back to main screen", id="go_back")

    @on(Button.Pressed, "#start_test_button")
    def start_benchmark(self) -> None:
        tester_logger.info("Starting benchmark")

        self.cores_use = self.query_one("#cores_to_use", Input).value
        if not self.cores_use: self.cores_use = 2
        self.stress_time = self.query_one("#stress_time", Input).value
        if not self.stress_time: self.stress_time = 10 
        tester_logger.debug(f"Test configuration: {self.cores_use} cores | {self.stress_time}s of stress")

        self.app.switch_screen(TestScreen(self.stress_time, self.cores_use))

    @on(Button.Pressed, "#go_back")
    def go_back(self):
        self.app.pop_screen()
    
    def on_mount(self) -> None:
        self.title = "CPU Thermal Throttle test"
        self.sub_title = "Custom test configuration"
        self.query_one("#stress_time", Input).styles.width = 20
        self.query_one("#cores_to_use", Input).styles.width = 20

class TestScreen(Screen):

    def __init__(self, stress_time, cores):
        super().__init__()
        self.stress_time = int(stress_time)
        self.cpu_cores = cores
        self.completion_percentage = 100 / self.stress_time
        self.completion = 0.0

    def compose(self) -> ComposeResult:
            tester_logger.debug("Composing benchmark screen")
            yield Header()
            yield ProgressBar(total=100, id="completion_bar")
            yield Label("...", id="output")
            yield Button("Stop benchmark", id="stop_bnt", disabled=False)
            
    def on_mount(self):
        self.sub_title = "Testing CPU"
        self.timer = self.set_interval(1, self.tick)
        self.cpu_tester = cpuTester(stress_time=self.stress_time, cpu_cores=self.cpu_cores)
        self.cpu_tester.start_stress()
        tester_logger.info("Benchmark started")

    @on(Button.Pressed, "#stop_bnt")
    def force_stop_test(self):
        self.cpu_tester.stress_task_stop()
        self.timer.stop()
        self.app.switch_screen(ConfigScreen())

    async def tick(self):
        if self.completion >= 100:
            tester_logger.info("Stress time finished! Finishing tasks")
            self.timer.stop()
            self.app.switch_screen(ResultScreen(self.cpu_tester))
        else:
            self.completion += self.completion_percentage
            self.query_one("#completion_bar", ProgressBar).update(progress=float(self.completion))
            self.current_temp, self.current_clock = self.cpu_tester.benchmark_data()
            self.query_one("#output", Label).update(f"Current temp: {self.current_temp:.2f}C | Completion: {self.completion:.1f}%")

class ResultScreen(Screen):

    def __init__(self, cpu_tester):
        super().__init__()
        self.temp_history, self.clock_history = cpu_tester.return_benchmark_history()
        self.thermal_throttle_detected = cpu_tester.check_for_thermal_throttle()

    def compose(self) -> ComposeResult:
        tester_logger.debug("Composing result screen...")
        yield Header()
        yield Static("Benchmark done! Here's the results:")
        yield Static(f"Max temperature: {max(self.temp_history)}C | Max clock: {max(self.clock_history):.2f} Ghz")
        yield Static(f"Thermal throttle status: {"Not detected" if not self.thermal_throttle_detected else "Detected"}")
        with Horizontal():
            yield Button("See charts", id="chart_button")
            yield Button("Exit", id="exit_program")

    @on(Button.Pressed, "#exit_program")
    def exitProgram(self):
        tester_logger.info("Exiting program...")
        self.app.exit()

    @on(Button.Pressed, "#chart_button")
    def seeChart(self):
        self.app.push_screen(ChartScreen(self.clock_history, self.temp_history))

    def on_mount(self) -> None:
        self.sub_title = "Test results"

class ChartScreen(Screen):

    def __init__(self, clock_history, temp_history):
        super().__init__()
        self.clock_history = clock_history
        self.temp_history = temp_history
        self.temp_time = list(range(len(self.temp_history)))
        self.clock_time = list(range(len(self.clock_history)))

    def compose(self) -> ComposeResult:
        yield Header()
        yield PlotextPlot(id="temp_plot")
        yield PlotextPlot(id="clock_plot")
        yield Button("Go back", id="go_back_button")

    def on_mount(self):
        temp_plt = self.query_one("#temp_plot",PlotextPlot).plt
        temp_plt.plot(self.temp_time, self.temp_history)
        temp_plt.title("Temperature chart")
        clock_plt = self.query_one("#clock_plot", PlotextPlot).plt
        clock_plt.plot(self.clock_time, self.clock_history)
        clock_plt.title("Clock chart")

    @on(Button.Pressed, "#go_back_button")
    def goBack(self):
        self.app.pop_screen()