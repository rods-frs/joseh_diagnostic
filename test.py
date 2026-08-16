import threading
import time
import psutil
import subprocess

temp_history = []
clock_history = []
stop_event = threading.Event()

def testing_data_task():
    while not stop_event.is_set():
        global temp_history
        current_temp = psutil.sensors_temperatures()
        current_temp = current_temp["k10temp"][0].current
        temp_history.append(current_temp)

        global clock_history
        clock = psutil.cpu_freq().current
        clock = clock / 1000
        clock_history.append(clock)

        time.sleep(1)

def stress_task():
    subprocess.run(["stress-ng", "--cpu", "4", "--timeout", "20s"])

# start background thread
t = threading.Thread(target=testing_data_task, daemon=True)
t.start()

# run main blocking task
stress_task()

# stop background thread and wait
stop_event.set()
t.join()

idx = 0

temp_average = sum(temp_history) / len(temp_history)
clock_average = sum(clock_history) / len(clock_history)
print(f"Average temperature: {temp_average:.2f}C | Average clock: {clock_average:.2f}GhZ")