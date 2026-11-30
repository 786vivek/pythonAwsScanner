import tkinter as tk
from tkinter import ttk
import subprocess
import psutil


def scan_wifi():
    try:
        # Scan nearby Wi-Fi networks
        output = subprocess.check_output(
            [
                "nmcli",
                "-t",
                "-f",
                "SSID,SIGNAL,RATE",
                "dev",
                "wifi"
            ],
            stderr=subprocess.DEVNULL
        ).decode()

        networks = []

        for line in output.splitlines():

            parts = line.split(":")

            if len(parts) >= 3:

                ssid = parts[0].strip()
                signal = parts[1].strip()
                speed = parts[2].strip()

                if ssid:

                    try:
                        signal_value = int(signal)
                    except:
                        signal_value = 0

                    networks.append(
                        (ssid, signal_value, speed)
                    )

        # Sort by signal strength
        networks.sort(
            key=lambda x: x[1],
            reverse=True
        )

        # Clear table
        wifi_list.delete(*wifi_list.get_children())

        # Insert rows
        for net in networks:
            wifi_list.insert(
                "",
                tk.END,
                values=(
                    net[0],
                    f"{net[1]}%",
                    net[2]
                )
            )

    except Exception as e:
        print("Error:", e)


# Example Method
def BC():
    print("BC Method Executed")


# Show Wi-Fi Adapter + MAC Address
def show_adapter_info():

    adapter_name = "Not Found"
    mac_address = "Not Found"

    try:
        # Detect Wi-Fi Adapter
        output = subprocess.check_output(
            ["iw", "dev"],
            stderr=subprocess.DEVNULL
        ).decode()

        for line in output.splitlines():

            line = line.strip()

            if line.startswith("Interface"):
                adapter_name = line.split()[1]
                break

        # Get MAC Address
        interfaces = psutil.net_if_addrs()

        if adapter_name in interfaces:

            for addr in interfaces[adapter_name]:

                # AF_LINK = MAC Address
                if str(addr.family) == "AddressFamily.AF_PACKET":
                    mac_address = addr.address

        # Show in input box
        info_entry.delete(0, tk.END)

        info_entry.insert(
            0,
            f"Adapter: {adapter_name} | MAC: {mac_address}"
        )

    except Exception as e:

        info_entry.delete(0, tk.END)
        info_entry.insert(0, f"Error: {e}")


# GUI Window
root = tk.Tk()
root.title("Wi-Fi Scanner")
root.geometry("750x500")

# Title
title_label = ttk.Label(
    root,
    text="Nearby Wi-Fi Networks",
    font=("Arial", 18)
)
title_label.pack(pady=10)

# Scan Button
scan_button = ttk.Button(
    root,
    text="Scan Networks",
    command=scan_wifi
)
scan_button.pack(pady=5)

# BC Button
bc_button = ttk.Button(
    root,
    text="Run BC Method",
    command=BC
)
bc_button.pack(pady=5)

# Adapter Info Button
adapter_button = ttk.Button(
    root,
    text="Show Wi-Fi Adapter + MAC",
    command=show_adapter_info
)
adapter_button.pack(pady=5)





# Input Box
info_entry = ttk.Entry(
    root,
    width=80,
    font=("Arial", 11)
)
info_entry.pack(pady=10)

# Table Columns
columns = ("SSID", "Signal", "Speed")

wifi_list = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=15
)

# Headings
wifi_list.heading("SSID", text="Wi-Fi Name")
wifi_list.heading("Signal", text="Signal Strength")
wifi_list.heading("Speed", text="Speed")

# Column Width
wifi_list.column("SSID", width=350)
wifi_list.column("Signal", width=150)
wifi_list.column("Speed", width=150)

wifi_list.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

# Run GUI
root.mainloop()