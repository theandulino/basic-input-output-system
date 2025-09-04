def bios():
    print("Basic Input Output System (BIOS) Simulation")
    print("===========================================")
    print("1. System Information")
    print("2. Boot Device Selection")
    print("3. Exit")

    while True:
        choice = input("Select an option (1-3): ")
        if choice == "1":
            print("\nSystem Information:")
            print("CPU: Python Virtual Processor")
            print("RAM: 4GB")
            print("Storage: 128GB SSD\n")
        elif choice == "2":
            print("\nBoot Device Selection:")
            print("a) SSD")
            print("b) USB Drive")
            print("c) Network Boot")
            device = input("Choose boot device (a-c): ")
            print(f"Boot device '{device}' selected.\n")
        elif choice == "3":
            print("Exiting BIOS...")
            break
        else:
            print("Invalid option. Please try again.\n")

if __name__ == "__main__":
    bios()