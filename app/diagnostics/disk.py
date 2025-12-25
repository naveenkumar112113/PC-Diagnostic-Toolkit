import subprocess
import re

def list_disks():
    out = subprocess.check_output("lsblk -dn -o NAME", shell=True).decode()
    return ["/dev/" + d for d in out.split()]

def smart_health(disk):
    try:
        data = subprocess.check_output(
            f"smartctl -a {disk}", shell=True, stderr=subprocess.DEVNULL
        ).decode()

        reallocated = int(re.search(r"Reallocated_Sector_Ct\s+\d+\s+\d+\s+\d+\s+\w+\s+(\d+)", data).group(1))
        pending = int(re.search(r"Current_Pending_Sector\s+\d+\s+\d+\s+\d+\s+\w+\s+(\d+)", data).group(1))

        if reallocated == 0 and pending == 0:
            return "GOOD", "GREEN"
        elif reallocated < 10:
            return "WARNING", "YELLOW"
        else:
            return "BAD", "RED"

    except:
        return "UNKNOWN", "GRAY"
