# Take input to check CPU threshold
import psutil

cpu_threshold = int(input("Enter CPU threshold value: "))
cpu_usage = psutil.cpu_percent(interval=1)
if cpu_usage > cpu_threshold:
    print(f"CPU usage is above threshold: {cpu_usage}% > {cpu_threshold}%")

    #pypi.org is the official repository for python packages

    #python3 -m venv .venv source .venv/bin/activate
    # python3 -m pip install package-name
    #python3 -m pip install psutil
    #python3 Day01/Pratice/06check_cpu_threshold.py
    #deactivate

    # assignments https://github.com/TrainWithShubham/python-for-devops

    #train with shubham
    # linkedin
    # discord
