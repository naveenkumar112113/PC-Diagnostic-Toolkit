import subprocess

def gpu_info():
    return subprocess.check_output("glxinfo | grep 'OpenGL renderer'", shell=True).decode()
