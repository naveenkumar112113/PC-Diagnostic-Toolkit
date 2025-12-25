import subprocess
import re

def battery_available():
    try:
        out = subprocess.check_output("upower -e | grep BAT", shell=True).decode()
        return True if out.strip() else False
    except:
        return False


def battery_health():
    if not battery_available():
        return None, "NO BATTERY", "GRAY"

    data = subprocess.check_output(
        "upower -i $(upower -e | grep BAT)",
        shell=True
    ).decode()

    design = float(re.search(r"energy-full-design:\s+([\d.]+)", data).group(1))
    full = float(re.search(r"energy-full:\s+([\d.]+)", data).group(1))

    wear = round((1 - (full / design)) * 100, 2)

    if wear < 20:
        return wear, "GOOD", "GREEN"
    elif wear < 40:
        return wear, "WARNING", "YELLOW"
    else:
        return wear, "BAD", "RED"
