import tkinter as tk
from tkinter import ttk
import platform
import subprocess
from unittest import result

def scan_wifi():
    try:
        # Scan Wi-Fi networks using nmcli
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

        # Sort by signal strength (highest first)
        networks.sort(key=lambda x: x[1], reverse=True)

        # Clear old data
        wifi_list.delete(*wifi_list.get_children())

        # Insert new data
        for net in networks:
            wifi_list.insert(
                "",
                tk.END,
                values=(net[0], f"{net[1]}%", net[2])
            )

    except Exception as e:
        print("Error:", e)

def detect_wifi_adapter():
    adapter_name = "Not Found"

    try:
        os_name = platform.system()

        # Linux Detection
        if os_name == "Linux":
            output = subprocess.check_output(
                ["iw", "dev"],
                stderr=subprocess.DEVNULL
            ).decode()

            for line in output.splitlines():
                line = line.strip()

                if line.startswith("Interface"):
                    adapter_name = line.split()[1]
                    # Input Box
                    adapter_entry1 = ttk.Entry(root, width=40, font=("Arial", 12))
                    adapter_entry1.pack(pady=10)

                    
                    break

        # Windows Detection
        elif os_name == "Windows":
            output = subprocess.check_output(
                ["netsh", "wlan", "show", "interfaces"]
            ).decode(errors="ignore")

            for line in output.splitlines():
                if "Name" in line:
                    adapter_name = line.split(":")[1].strip()
                    break

        else:
            adapter_name = "Unsupported OS"

    except Exception as e:
        adapter_name = f"Error: {e}"

    # Show output in input box
    adapter_entry.delete(0, tk.END)
    adapter_entry.insert(0, adapter_name)

def showallWifi_networks():
    result = subprocess.check_output(["iw", "dev"]).decode()

    for line in result.splitlines():
        line = line.strip()

        if line.startswith("Interface"):
         adapter_name = line.split()[1]
         print("Wi-Fi Adapter:", adapter_name)
            # Show networks in dropdown
      
# GUI Window
root = tk.Tk()
root.title("Wi-Fi Adapter Detector")
root.geometry("450x200")
root.resizable(False, False)

# Title Label
title_label = ttk.Label(
    root,
    text="Wi-Fi Adapter Detector",
    font=("Arial", 16)
)
title_label.pack(pady=15)

# Input Box
adapter_entry = ttk.Entry(root, width=40, font=("Arial", 12))
adapter_entry.pack(pady=10)

# Detect Button
detect_button = ttk.Button(
    root,
    text="Detect Wi-Fi Adapter",
    command=detect_wifi_adapter
)
detect_button.pack(pady=10)

# Scan Button
scan_button = ttk.Button(
    root,
    text="Scan Networks",
    command=scan_wifi
)
scan_button.pack(pady=10)

# Table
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
wifi_list.column("SSID", width=300)
wifi_list.column("Signal", width=150)
wifi_list.column("Speed", width=150)

wifi_list.pack(fill="both", expand=True, padx=10, pady=10)


# Run GUI
root.mainloop()

