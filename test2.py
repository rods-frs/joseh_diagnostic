import psutil
temps = psutil.sensors_temperatures()
for source, entries in temps.items():
    for entry in entries:
        print(entry.high)      # throttle warning threshold
        print(entry.critical)  # critical/shutdown threshold