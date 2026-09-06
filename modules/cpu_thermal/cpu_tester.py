import subprocess
import threading
import logging
from common.cpu_temp import get_current_temp
from common.cpu_clock import get_current_clock
import psutil

tester_logger = logging.getLogger("thTester")

class cpuTester:

    def __init__(self, stress_time, cpu_cores):
        super().__init__()
        tester_logger.info("== STARTING NEW SESSION ==")
        self.stress_time = str(stress_time)
        self.cores = str(cpu_cores)
        self.temp_history = []
        self.clock_history = []

    def start_stress(self):
        self.stress_process = threading.Thread(target=self.stress_command, daemon=True)
        self.stress_process.start()

    def stress_command(self):
        tester_logger.debug("Starting stress-ng process via subprocess...")
        self.subprocess_process = subprocess.Popen(["stress-ng", "--cpu", self.cores, "--timeout", f"{self.stress_time}s"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def stress_task_stop(self):
        tester_logger.info("Terminating stress-ng process")
        self.subprocess_process.terminate()

    def benchmark_data(self):
        self.current_temp = get_current_temp()
        self.current_clock = get_current_clock()
        self.temp_history.append(self.current_temp)
        self.clock_history.append(self.current_clock)
        return self.current_temp, self.current_clock

    def return_benchmark_history(self):
        return self.temp_history, self.clock_history

    def check_for_thermal_throttle(self):
        idx = 0
        self.clock_boost = max(self.clock_history) - 0.5
        for temp in self.temp_history:
            if temp >= 95:
                if len(self.temp_history) - idx >= 11:
                    future_idx = idx + 11
                else:
                    future_idx = (len(self.temp_history) - idx) + idx
                temp_checker = sum(value >= 95 for value in self.temp_history[idx:future_idx]) >= 7
                clock_checker = sum(value <= self.clock_boost for value in self.clock_history[idx:future_idx]) >= 7
                if temp_checker and clock_checker: return True
            idx += 1
        return False