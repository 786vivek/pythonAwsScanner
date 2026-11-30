import tkinter as tk
import subprocess

# Function to run Linux command
def run_command():
    #command = "ls -l"   # Linux command
    command = "ls -l"   # Linux command


    try:
        result = subprocess.check_output(
            command,
            shell=True,
            text=True
        )

        # Clear old text
        output_box.delete("1.0", tk.END)

        # Insert new result
        output_box.insert(tk.END, result)

    except subprocess.CalledProcessError as e:
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, f"Error:\n{e}")

# Create window
root = tk.Tk()
root.title("Linux Command Runner")
root.geometry("600x400")

# Button
run_button = tk.Button(
    root,
    text="Run Command",
    command=run_command
)
run_button.pack(pady=10)

# Output text box
output_box = tk.Text(root, height=20, width=70)
output_box.pack(padx=10, pady=10)

# Start GUI
root.mainloop()