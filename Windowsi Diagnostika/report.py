
import platform
import socket
import subprocess
from datetime import datetime

import psutil


def create_diagnostic_report():
    report = []

    report.append("=" * 45)
    report.append("       WINDOWS IT DIAGNOSTIC REPORT")
    report.append("=" * 45)

    report.append(f"Report date: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")

    # System information
    report.append("\n--- SYSTEM INFORMATION ---")
    report.append(f"Computer name: {socket.gethostname()}")
    report.append(f"Operating system: {platform.system()}")
    report.append(f"Windows version: {platform.version()}")
    report.append(f"Processor: {platform.processor()}")

    memory = psutil.virtual_memory()
    report.append(f"Total RAM: {memory.total / (1024 ** 3):.2f} GB")
    report.append(f"Used RAM: {memory.used / (1024 ** 3):.2f} GB")
    report.append(f"RAM usage: {memory.percent}%")

    # Network diagnostics
    report.append("\n--- NETWORK DIAGNOSTICS ---")

    try:
        ip_address = socket.gethostbyname(socket.gethostname())
        report.append(f"Local IP address: {ip_address}")
    except socket.gaierror:
        report.append("Could not retrieve IP address.")

    try:
        result = subprocess.run(
            ["ping", "-n", "1", "-w", "3000", "1.1.1.1"],
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode == 0:
            report.append("Internet connectivity: ONLINE")
        else:
            report.append("Internet connectivity: OFFLINE or unreachable")

    except subprocess.TimeoutExpired:
        report.append("Internet connectivity: TEST TIMED OUT")

    # Disk information
    report.append("\n--- DISK INFORMATION ---")

    try:
        disk = psutil.disk_usage("C:\\")
        report.append(f"Total disk space: {disk.total / (1024 ** 3):.2f} GB")
        report.append(f"Used disk space: {disk.used / (1024 ** 3):.2f} GB")
        report.append(f"Free disk space: {disk.free / (1024 ** 3):.2f} GB")
        report.append(f"Disk usage: {disk.percent}%")
    except OSError:
        report.append("Could not retrieve disk information.")

    report.append("\n" + "=" * 45)
    report.append("END OF REPORT")

    # Save report
    with open("diagnostic_report.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("\nDiagnostic report saved successfully!")
    print("File name: diagnostic_report.txt")
