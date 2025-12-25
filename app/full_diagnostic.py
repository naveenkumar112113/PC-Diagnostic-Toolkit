from diagnostics.disk import list_disks, smart_health
from diagnostics.cpu import cpu_stress
from diagnostics.ram import ram_stress
from diagnostics.battery import battery_health
from diagnostics.gpu import gpu_info
from diagnostics.network import speed_test
from diagnostics.temperature import generate_temp_graph
from reports.generate_pdf import create_pdf
from utils.serial import get_serial
from database.service import save_service

def run_selected_diagnostics(customer, bill, options, progress_cb):
    report = {}
    steps = sum(options.values())
    done = 0

    def step(name):
        nonlocal done
        done += 1
        progress_cb(name, int((done / steps) * 100))

    report["Customer"] = customer
    report["Bill No"] = bill
    report["Serial"] = get_serial()

    if options["disk"]:
        disks = []
        for d in list_disks():
            status, _ = smart_health(d)
            disks.append(f"{d}: {status}")
        report["Disk Health"] = ", ".join(disks)
        step("Disk Health Check")

    if options["cpu"]:
        cpu_stress(30)
        report["CPU Stress"] = "PASSED"
        step("CPU Stress Test")

    if options["ram"]:
        ram_stress(30)
        report["RAM Stress"] = "PASSED"
        step("RAM Stress Test")

    if options["battery"]:
        wear, status, _ = battery_health()
        report["Battery"] = "Not Available" if wear is None else f"{wear}% ({status})"
        step("Battery Health Check")

    if options["gpu"]:
        report["GPU"] = gpu_info()
        step("GPU Diagnostics")

    if options["network"]:
        report["Network"] = speed_test()
        step("Network Speed Test")

    if options["temperature"]:
        generate_temp_graph()
        report["Temperature"] = "Completed"
        step("Temperature Stress")

    create_pdf(report)

    # Save history
    save_service(
        serial=report["Serial"],
        customer=customer,
        bill=bill
    )
