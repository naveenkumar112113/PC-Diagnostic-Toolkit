import tkinter as tk
from tkinter import ttk, messagebox
from full_diagnostic import run_selected_diagnostics

root = tk.Tk()
root.title("PC Diagnostic Toolkit")
root.geometry("900x620")

# HEADER
tk.Label(root, text="PC Diagnostic Toolkit", font=("Arial", 22, "bold")).pack(pady=10)

# CUSTOMER INPUT
top = tk.Frame(root)
top.pack()

tk.Label(top, text="Customer Name").grid(row=0, column=0, padx=5)
customer = tk.Entry(top, width=30)
customer.grid(row=0, column=1)

tk.Label(top, text="Bill No").grid(row=0, column=2, padx=5)
bill = tk.Entry(top, width=20)
bill.grid(row=0, column=3)

# OPTIONS
opts = {
    "disk": tk.BooleanVar(value=True),
    "cpu": tk.BooleanVar(value=True),
    "ram": tk.BooleanVar(value=True),
    "battery": tk.BooleanVar(value=True),
    "gpu": tk.BooleanVar(value=True),
    "network": tk.BooleanVar(value=True),
    "temperature": tk.BooleanVar(value=True)
}

box = tk.LabelFrame(root, text="Select Diagnostics")
box.pack(pady=15)

for i, (k, v) in enumerate(opts.items()):
    tk.Checkbutton(box, text=k.upper(), variable=v).grid(row=i//2, column=i%2, sticky="w", padx=20)

# STATUS
status = tk.StringVar(value="Idle")
tk.Label(root, textvariable=status, font=("Arial", 12), fg="blue").pack()

progress = ttk.Progressbar(root, length=500)
progress.pack(pady=10)

def update_progress(text, value):
    status.set(f"Running: {text}")
    progress["value"] = value
    root.update_idletasks()

def start():
    if not customer.get():
        messagebox.showerror("Error", "Enter Customer Name")
        return

    progress["value"] = 0
    run_selected_diagnostics(
        customer.get(),
        bill.get(),
        {k: v.get() for k, v in opts.items()},
        update_progress
    )
    status.set("Completed ✔")
    messagebox.showinfo("Done", "Diagnostic completed & saved")

tk.Button(
    root,
    text="START DIAGNOSTIC",
    bg="green",
    fg="white",
    font=("Arial", 14, "bold"),
    command=start
).pack(pady=20)

root.mainloop()
