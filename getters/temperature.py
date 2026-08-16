import psutil
import logging
from time import sleep

temp_logger = logging.getLogger("TEMP")

def get_current_temp():
    current_temp = psutil.sensors_temperatures()
    current_temp = current_temp["k10temp"][0].current
    current_temp = current_temp
    return current_temp

def get_temp_history(interval=1, times=20):
    temp_logger.debug(f"Starting creation of temperature history for {times} seconds with interval of {interval} second(s) between values")
    temp_history = []
    for _ in range(times):
        current_temp = get_current_temp()
        temp_logger.debug(f"Current temp: {current_temp:.2f}C")
        temp_history.append(current_temp)
        sleep(interval)
    temp_logger.debug("Time's out. Returning temperature history")
    return temp_history
