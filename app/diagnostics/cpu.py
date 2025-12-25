import subprocess

def cpu_stress(seconds=60):
    subprocess.run(f"stress-ng --cpu 0 --timeout {seconds}s", shell=True)
