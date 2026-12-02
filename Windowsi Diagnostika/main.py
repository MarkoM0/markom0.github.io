from system_info import show_system_info
from network_check import show_network_info
from disk_info import show_disk_info
from report import create_diagnostic_report
from health_check import show_health_check
from logger import write_log

def show_menu():
    print("\n" + "=" * 40)
    print("       WINDOWS IT DIAGNOSTICS")
    print("=" * 40)
    print("1. System Information")
    print("2. Network Diagnostics")
    print("3. Disk Information")
    print("4. Save Diagnostic Report")
    print("5. System Health Check")
    print("6. Exit")
    print("=" * 40)



def main():
    print("\nTeretulemast Windowsi IT Diagnostikasse!")

    while True:
        show_menu()
        choice = input("\nVali (1-6): ").strip()

        if choice == "1":
            write_log("System Information selected")
            show_system_info()

        elif choice == "2":
            write_log("Network Diagnostics selected")
            show_network_info()

        elif choice == "3":
            write_log("Disk Information selected")
            show_disk_info()

        elif choice == "4":
            write_log("Diagnostic Report selected")
            create_diagnostic_report()

        elif choice == "5":
            write_log("System Health Check selected")
            show_health_check()

        elif choice == "6":
            write_log("Program closed!")
            print("\nProgramm lõpetas töö!")
            break

        else:
            write_log(f"Valesti sisestatud valik: {choice}")
            print("\nVigane valik! Proovi uuesti.")


if __name__ == "__main__":
    main()
