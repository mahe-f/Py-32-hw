import tkinter as tk

# Function to calculate simple and compound interest
def calculate_interest():
    try:
        P = float(entry_principal.get())
        T = float(entry_time.get())
        R = float(entry_rate.get())
        
        # Simple Interest
        SI = (P * T * R) / 100
        
        # Compound Interest (annual compounding)
        CI = P * ((1 + R/100) ** T) - P
        
        # Display results
        label_result_si.config(text=f"Simple Interest: {SI:.2f}")
        label_result_ci.config(text=f"Compound Interest: {CI:.2f}")
    except ValueError:
        label_result_si.config(text="Please enter valid numbers")
        label_result_ci.config(text="")

# Create main window
root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x400")

# Heading
heading = tk.Label(root, text="Interest Calculator", font=("Arial", 16, "bold"))
heading.pack(pady=20)

# Frame for input fields
frame = tk.Frame(root)
frame.pack(pady=10)

# Principal
tk.Label(frame, text="Principal:").grid(row=0, column=0, padx=10, pady=5, sticky='e')
entry_principal = tk.Entry(frame)
entry_principal.grid(row=0, column=1, padx=10, pady=5)

# Time in years
tk.Label(frame, text="Time (Years):").grid(row=1, column=0, padx=10, pady=5, sticky='e')
entry_time = tk.Entry(frame)
entry_time.grid(row=1, column=1, padx=10, pady=5)

# Rate of Interest
tk.Label(frame, text="Rate of Interest (%):").grid(row=2, column=0, padx=10, pady=5, sticky='e')
entry_rate = tk.Entry(frame)
entry_rate.grid(row=2, column=1, padx=10, pady=5)

# Calculate Button
calc_button = tk.Button(root, text="Calculate", command=calculate_interest)
calc_button.pack(pady=15)

# Labels to display results
label_result_si = tk.Label(root, text="Simple Interest: ", font=("Arial", 12))
label_result_si.pack(pady=5)

label_result_ci = tk.Label(root, text="Compound Interest: ", font=("Arial", 12))
label_result_ci.pack(pady=5)

# Start Tkinter event loop
root.mainloop()
