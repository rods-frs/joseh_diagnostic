import psutil
from time import sleep
import logging

clock_logger = logging.getLogger("CLOCK")

def get_current_clock():
    clock = psutil.cpu_freq().current
    clock = clock / 1000
    return clock

def get_clock_history(interval=1, times=20):
    clock_logger.debug(f"Starting creation of clock history for {times} seconds with interval of {interval} second(s) between values")
    clock_history = []
    for _ in range(times):
        current_clock = get_current_clock()
        clock_logger.debug(f"Current clock: {current_clock:.2f}Ghz")
        clock_history.append(current_clock)
        sleep(interval)
    clock_logger.debug("Time's out. Returning clock history")
    return clock_history