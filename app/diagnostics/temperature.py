import psutil
import matplotlib.pyplot as plt

def generate_temp_graph():
    temps = psutil.sensors_temperatures()
    cpu = temps['coretemp'][0].current

    plt.plot([0,1,2], [cpu-5, cpu, cpu+5])
    plt.title("CPU Temperature Stress")
    plt.savefig("assets/temp_graph.png")
