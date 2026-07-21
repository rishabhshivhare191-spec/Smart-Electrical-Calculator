import tkinter as tk
from tkinter import messagebox

# ================== MAIN WINDOW ==================
root = tk.Tk()
root.title("Electrical Circuit Calculator")
root.geometry("750x680")
root.configure(bg="#FEFFFE")

tk.Label(root, text="Electrical Circuit Calculator", 
         font=("Arial", 18, "bold"), bg="#FFFFFF", fg="#f6ff00").pack(pady=15)

# ================== 1. OHM'S LAW ==================
tk.Label(root, text="1. Ohm's Law (V, I, R)", font=("Arial", 14, "bold"), bg="#ff0000").pack(anchor="w", padx=30, pady=(10,5))

frame1 = tk.Frame(root, bg="#ffff00")
frame1.pack(fill="x", padx=30, pady=5)

tk.Label(frame1, text="Voltage (V)  :", bg="#fff000").grid(row=0, column=0, sticky="w", pady=5)
entry_v = tk.Entry(frame1, width=20)
entry_v.grid(row=0, column=1, padx=50)

tk.Label(frame1, text="Current (I)   :", bg="#fff000").grid(row=1, column=0, sticky="w", pady=5)
entry_i = tk.Entry(frame1, width=20)
entry_i.grid(row=1, column=1, padx=50)

tk.Label(frame1, text="Resistance (R):", bg="#fff000").grid(row=2, column=0, sticky="w", pady=5)
entry_r = tk.Entry(frame1, width=20)
entry_r.grid(row=2, column=1, padx=50)

def ohm_law():
    try:
        v = entry_v.get().strip()
        i = entry_i.get().strip()
        r = entry_r.get().strip()

        if v and i:
            result = float(v) / float(i)
            lbl_result1.config(text=f"Resistance (R) = {result:.3f} Ω")
        elif v and r:
            result = float(v) / float(r)
            lbl_result1.config(text=f"Current (I) = {result:.4f} A")
        elif i and r:
            result = float(i) * float(r)
            lbl_result1.config(text=f"Voltage (V) = {result:.2f} V")
        else:
            messagebox.showwarning("Input Error", "Koi bhi 2 values daalo!")
    except:
        messagebox.showerror("Error", "Valid numbers daalo!")

tk.Button(frame1, text="Calculate Ohm's Law", command=ohm_law, bg="#3b82f6", fg="white").grid(row=3, column=1, pady=10)
lbl_result1 = tk.Label(frame1, text="", font=("Arial", 11), fg="green", bg="#f0f4f8")
lbl_result1.grid(row=4, column=0, columnspan=2, pady=5)

# ================== 2. SERIES & PARALLEL ==================
tk.Label(root, text="2. Series aur Parallel Resistance", font=("Arial", 14, "bold"), bg="#ff0000").pack(anchor="w", padx=30, pady=(20,5))

frame2 = tk.Frame(root, bg="#fff000")
frame2.pack(fill="x", padx=30, pady=5)

tk.Label(frame2, text="R1 (Ω):", bg="#fff000").grid(row=0, column=0, padx=5)
entry_r1 = tk.Entry(frame2, width=20)
entry_r1.grid(row=0, column=1, padx=50)

tk.Label(frame2, text="R2 (Ω):", bg="#fff000").grid(row=0, column=2, padx=5)
entry_r2 = tk.Entry(frame2, width=20)
entry_r2.grid(row=0, column=3, padx=50)

def series_parallel():
    try:
        r1 = float(entry_r1.get())
        r2 = float(entry_r2.get())
        series = r1 + r2
        parallel = (r1 * r2) / (r1 + r2)
        lbl_result2.config(text=f"Series = {series:.2f} Ω          Parallel = {parallel:.2f} Ω")
    except:
        messagebox.showerror("Error", "Dono resistances daalo!")

tk.Button(frame2, text="Calculate Series & Parallel", command=series_parallel, bg="#10b981", fg="white").grid(row=1, column=1, columnspan=3, pady=10)
lbl_result2 = tk.Label(frame2, text="", font=("Arial", 11), fg="blue", bg="#ffffff")
lbl_result2.grid(row=2, column=0, columnspan=4, pady=5)

# ================== 3. POWER CALCULATOR ==================
tk.Label(root, text="3. Power Calculation", font=("Arial", 14, "bold"), bg="#FF0000").pack(anchor="w", padx=30, pady=(20,5))

frame3 = tk.Frame(root, bg="#fff000")
frame3.pack(fill="x", padx=30, pady=5)

tk.Label(frame3, text="Voltage (V):", bg="#fff000").grid(row=0, column=0, padx=5)
entry_pv = tk.Entry(frame3, width=20)
entry_pv.grid(row=0, column=1, padx=50)

tk.Label(frame3, text="Current (I):", bg="#fff000").grid(row=0, column=2, padx=5)
entry_pi = tk.Entry(frame3, width=20)
entry_pi.grid(row=0, column=3, padx=50)

def power_calc():
    try:
        v = float(entry_pv.get())
        i = float(entry_pi.get())
        power = v * i
        lbl_result3.config(text=f"Power (P) = {power:.2f} Watt")
    except:
        messagebox.showerror("Error", "Voltage aur Current daalo!")

tk.Button(frame3, text="Calculate Power", command=power_calc, bg="#f59e0b", fg="white").grid(row=1, column=1, columnspan=3, pady=10)
lbl_result3 = tk.Label(frame3, text="", font=("Arial", 11), fg="purple", bg="#f0f4f8")
lbl_result3.grid(row=2, column=0, columnspan=4, pady=5)

# ================== CLEAR BUTTON ==================
def clear_all():
    entry_v.delete(0, tk.END)
    entry_i.delete(0, tk.END)
    entry_r.delete(0, tk.END)
    entry_r1.delete(0, tk.END)
    entry_r2.delete(0, tk.END)
    entry_pv.delete(0, tk.END)
    entry_pi.delete(0, tk.END)
    lbl_result1.config(text="")
    lbl_result2.config(text="")
    lbl_result3.config(text="")

tk.Button(root, text="Clear All", command=clear_all, bg="#ef4444", fg="white", font=("Arial", 10, "bold")).pack(pady=20)

tk.Label(root, text="Python Mini Project\nSecond Year Electrical Engineering", 
         font=("Arial", 9), bg="#bf00ff", fg="gray").pack(side="bottom", pady=15)

root.mainloop()