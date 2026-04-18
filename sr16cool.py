import tkinter as tk
from tkinter import ttk, messagebox
 
# ---------------- DATA ---------------- #

appliances = ["TV", "Fridge", "Washing Machine", "Computer", "Fan", "AC", "Food Processor", "Microwave", "WiFi"]
 
appliance_wattage = {
    "TV": 100, "Fridge": 150, "Washing Machine": 500, "Computer": 200, "Fan": 75,
    "AC": 1500, "Food Processor": 300, "Microwave": 1200, "WiFi": 20
}
 
cost_per_kwh = 0.13
 
# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()
root.title("Energy Usage Calculator")
root.geometry("1000x750")
 
# ---------------- INPUT FRAME ---------------- #

input_frame = tk.LabelFrame(root, text="Appliance Selection & Usage (hrs/day)")
input_frame.place(x=30, y=60, width=450, height=450)
 
selected_vars = {}
hours_entries = {}
 
for i, appliance in enumerate(appliances):
    var = tk.IntVar()
    chk = tk.Checkbutton(input_frame, text=appliance, variable=var)
    chk.grid(row=i, column=0, sticky="w", pady=5)
 
    entry = tk.Entry(input_frame, width=6)
    entry.grid(row=i, column=1)
    entry.insert(0, "0")
 
    selected_vars[appliance] = var
    hours_entries[appliance] = entry
 
# ---------------- TREEVIEW ---------------- #

table_frame = tk.LabelFrame(root, text="Appliance-wise Energy & Cost")
table_frame.place(x=500, y=60, width=460, height=250)
 
tree = ttk.Treeview(table_frame, columns=("Appliance", "Hours", "kWh", "Cost"), show="headings")
tree.heading("Appliance", text="Appliance")
tree.heading("Hours", text="Hours")
tree.heading("kWh", text="Energy (kWh)")
tree.heading("Cost", text="Cost ($)")
tree.pack(fill="both", expand=True)
 
# ---------------- OUTPUT ---------------- #

result_text = tk.Text(root, height=12)
result_text.place(x=30, y=530, width=930, height=200)
 
# ---------------- RESET FUNCTION ---------------- #

def reset_fields():
    # Reset checkboxes
    for var in selected_vars.values():
        var.set(0)

    # Clear hour entry fields
    for entry in hours_entries.values():
        entry.delete(0, tk.END)
        entry.insert(0, "0")

    # Clear the Treeview table
    for row in tree.get_children():
        tree.delete(row)

    # Clear the output text area
    result_text.delete("1.0", tk.END)
 
# ---------------- CALCULATE FUNCTION ---------------- #

def calculate():
    tree.delete(*tree.get_children())
    result_text.delete("1.0", tk.END)
 
    selected_appliances = [a for a in appliances if selected_vars[a].get() == 1]
 
    if not selected_appliances:
        messagebox.showwarning("Warning", "Select at least one appliance.")
        return
 
    try:
        usage_hours = {a: float(hours_entries[a].get()) for a in selected_appliances}
 
        energy = {
            a: round((appliance_wattage[a] * usage_hours[a]) / 1000, 2)
            for a in selected_appliances
        }
 
        costs = {
            a: round(energy[a] * cost_per_kwh, 2)
            for a in selected_appliances
        }
 
        daily = round(sum(energy.values()), 2)
        monthly = round(daily * 30, 2)
        yearly = round(daily * 365, 2)
 
        # Solar logic
        panel_output = 1.5
        panels = max(1, round(daily / panel_output))
        solar_energy = round(panels * panel_output, 2)
 
        saved_kwh = min(daily, solar_energy)
        saved_money = round(saved_kwh * cost_per_kwh, 2)
 
        total_cost = panels * 250 + 500
        break_even = round(total_cost / saved_money, 1) if saved_money > 0 else "N/A"
 
        # ---------------- TABLE ---------------- #
        for a in selected_appliances:
            tree.insert("", "end", values=(a, usage_hours[a], energy[a], f"${costs[a]}"))
 
        # ---------------- REPORT ---------------- #
        report = f"""
DAILY ENERGY REPORT
------------------------
Daily Energy: {daily} kWh
Monthly: {monthly} kWh
Yearly: {yearly} kWh
 
SOLAR ANALYSIS
------------------------
Panels Needed: {panels}
Solar Output: {solar_energy} kWh
 
SAVINGS
------------------------
Daily Savings: {saved_kwh} kWh | ${saved_money}
Monthly Savings: ${round(saved_money * 30, 2)}
Yearly Savings: ${round(saved_money * 365, 2)}
 
COST
------------------------
Total Solar Cost: ${total_cost}
Break-even: {break_even} days
"""
 
        result_text.insert(tk.END, report)
 
    except ValueError:
        messagebox.showerror("Error", "Enter a valid value.")
 
# ---------------- BUTTONS ---------------- #

btn = tk.Button(root, text="Calculate", command=calculate, bg="gold", fg="silver", font=("italics", 13, "bold"))
btn.place(x=500, y=330)

reset_btn = tk.Button(root, text="Reset", command=reset_fields, bg="lightgray", fg="black", font=("italics", 13, "bold"))
reset_btn.place(x=620, y=330)
 
# ---------------- RUN ---------------- #

root.mainloop()
