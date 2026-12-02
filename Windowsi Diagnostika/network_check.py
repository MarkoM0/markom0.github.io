
import socket
import subprocess


def show_network_info():
    print("\n" + "=" * 40)
    print("         NETWORK DIAGNOSTICS")
    print("=" * 40)

    # Computer hostname
    hostname = socket.gethostname()
    print(f"Computer name: {hostname}")

    # Local IP address
    try:
        ip_address = socket.gethostbyname(hostname)
        print(f"Local IP address: {ip_address}")
    except socket.gaierror:
        print("Could not retrieve IP address.")

    # Internet connection test
    print("\nChecking internet connection...")

    try:
        result = subprocess.run(
            ["ping", "-n", "1", "-w", "3000", "1.1.1.1"],
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode == 0:
            print("Internet connectivity: ONLINE")
        else:
            print("Internet connectivity: OFFLINE or unreachable")

    except subprocess.TimeoutExpired:
        print("Connection test timed out.")

    print("=" * 40)
