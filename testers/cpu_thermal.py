from getters.temperature import get_temp_history
from getters.clock import get_clock_history
import logging
import subprocess
import threading
from queue import Queue
from rich.console import Console
console = Console()

th_logger = logging.getLogger("TH")

def stress_task(stress_time):
    th_logger.debug("Starting stress test")
    subprocess.run(["stress-ng", "--cpu", "4", "--timeout", f"{stress_time}s"])
    th_logger.debug("Finished stress test")

def temp_getter(stress_time):
    th_logger.debug("Starting temperature monitoring")
    temp_history = get_temp_history(times=stress_time)
    th_logger.debug("Finished temperature monitoring")
    temp_results.put(temp_history)

def clock_getter(stress_time):
    th_logger.debug("Starting clock monitoring")
    clock_history = get_clock_history(times=stress_time)
    th_logger.debug("Finished clock monitoring")
    clock_results.put(clock_history)

def start_test(stress_time=120):

    with console.status(f"CPU stress test in progress. This will take: {stress_time/60} Minutes."):
        global clock_results
        global temp_results

        clock_results = Queue()
        temp_results = Queue()

        # start background thread
        temp_process = threading.Thread(target=temp_getter, daemon=True, args=(stress_time,))
        clock_process = threading.Thread(target=clock_getter, daemon=True, args=(stress_time,))
        temp_process.start()
        clock_process.start()

        # run main blocking task
        stress_task(stress_time)

        # stop background thread and wait
        th_logger.debug("Joining other processes")
        temp_process.join()
        clock_process.join()

        th_logger.debug("Getting test results")
        temp_history = temp_results.get()
        clock_history = clock_results.get()

        temp_average = sum(temp_history) / len(temp_history)
        clock_average = sum(clock_history) / len(clock_history)
        print(f"Average temperature: {temp_average:.2f}C | Average clock: {clock_average:.2f}GhZ")