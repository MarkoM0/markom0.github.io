
import psutil


def show_disk_info():
    print("\n" + "=" * 40)
    print("          DISK INFORMATION")
    print("=" * 40)

    disk = psutil.disk_usage("C:\\")

    total = disk.total / (1024 ** 3)
    used = disk.used / (1024 ** 3)
    free = disk.free / (1024 ** 3)

    print(f"Total disk space: {total:.2f} GB")
    print(f"Used disk space: {used:.2f} GB")
    print(f"Free disk space: {free:.2f} GB")
    print(f"Disk usage: {disk.percent}%")

    print("=" * 40)
