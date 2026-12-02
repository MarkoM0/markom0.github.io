
import psutil


def show_health_check():
    print("\n" + "=" * 40)
    print("         SYSTEM HEALTH CHECK")
    print("=" * 40)

    warnings = []

    # RAM check
    memory = psutil.virtual_memory()
    print(f"\nRAM usage: {memory.percent}%")

    if memory.percent >= 80:
        warnings.append("High RAM usage detected!")
    else:
        print("RAM status: NORMAL")

    # CPU check 
    cpu_usage = psutil.cpu_percent(interval=1)

    print(f"\nCPU kasutus: {cpu_usage}%")

    if cpu_usage >= 80:
        warnings.append("Tuvastatud Kõrge CPU kasutus!")
    else:
        print("CPU olek: Normaalne")      

    # Disk check
    disk = psutil.disk_usage("C:\\")
    print(f"Disk usage: {disk.percent}%")
    free_gb = disk.free / (1024 ** 3)
    print(f"vabasta kettaruumi: {free_gb:.2f} GB")

    if free_gb < 10:
        warnings.append("Vähe kettaruumi! Vabasta esimesel võimalusel!")
        
    if disk.percent >= 80:
        warnings.append("High disk usage detected!")
    else:
        print("Disk status: NORMAL")

    # Overall status
    print("\n--- OVERALL STATUS ---")

    if warnings:
        print("WARNING: Attention required!")
        for warning in warnings:
            print(f"- {warning}")
    else:
        print("SYSTEM STATUS: HEALTHY")
        print("No major issues detected.")

    print("=" * 40)
