
import platform
import psutil
import socket


def show_system_info():
    print("\n" + "=" * 40)
    print("         SYSTEM INFORMATION")
    print("=" * 40)

    print(f"Computer name: {socket.gethostname()}")
    print(f"Operating system: {platform.system()}")
    print(f"Windows version: {platform.version()}")
    print(f"Processor: {platform.processor()}")

    memory = psutil.virtual_memory()

    total_ram = memory.total / (1024 ** 3)
    used_ram = memory.used / (1024 ** 3)

    print(f"\nTotal RAM: {total_ram:.2f} GB")
    print(f"Used RAM: {used_ram:.2f} GB")
    print(f"RAM usage: {memory.percent}%")

    print("=" * 40)
