import subprocess

def speed_test():
    return subprocess.check_output("speedtest-cli --simple", shell=True).decode()
