#https://forums.raspberrypi.com/viewtopic.php?t=26777
import subprocess
from time import sleep

y=(0.1)
subprocess.Popen(["python3", "raspberry_pi_eye_tracker.py"], cwd = "/home/kylemaciej/Downloads/CS437FinalProject")
sleep(y)
subprocess.Popen(["python3", "raspberry_pi_hr_watcher.py"], cwd = "/home/kylemaciej/Downloads/CS437FinalProject")
sleep (y)
subprocess.Popen(["python3", "raspberry_pi_watcher.py"], cwd = "/home/kylemaciej/Downloads/CS437FinalProject")
sleep (y)