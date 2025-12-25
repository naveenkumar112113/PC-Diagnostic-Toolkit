def ram_stress(seconds=60):
    subprocess.run(f"stress-ng --vm 2 --vm-bytes 80% --timeout {seconds}s", shell=True)
