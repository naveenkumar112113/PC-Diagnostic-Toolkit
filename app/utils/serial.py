import subprocess

def get_serial():
    try:
        return subprocess.check_output(
            "dmidecode -s system-serial-number",
            shell=True
        ).decode().strip()
    except:
        return "UNKNOWN"
