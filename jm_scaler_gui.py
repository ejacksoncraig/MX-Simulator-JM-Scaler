import tkinter as tk
from tkinter import filedialog, messagebox
import os

def scale_jm_file(input_file, sx, sy, sz, output_file):
    """Core scaling logic from original script"""
    try:
        with open(input_file) as f:
            lines = f.readlines()
        
        if lines[0] != "JM1\n":
            return False, "Not a valid JM1 file"
        
        with open(output_file, "w") as out:
            for l in lines:
                if l.count(" ") == 7:
                    x = l.partition(" ")
                    y = x[2].partition(" ")
                    z = y[2].partition(" ")
                    rest = z[2]
                    x = float(x[0]) * sx
                    y = float(y[0]) * sy
                    z = float(z[0]) * sz
                    out.write(str(x) + " " + str(y) + " " + str(z) + " " + rest)
                else:
                    out.write(l)
        
        return True, "JM file scaled successfully!"
    except Exception as e:
        return False, str(e)

class JMScalerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("JM Scaler - MX Simulator")
        self.root.geometry("500x350")
        
        # Input file
        tk.Label(root, text="Input .jm file:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.input_path = tk.StringVar()
        tk.Entry(root, textvariable=self.input_path, width=40).grid(row=0, column=1, padx=10, pady=10)
        tk.Button(root, text="Browse", command=self.browse_input).grid(row=0, column=2, padx=10, pady=10)
        
        # Uniform scaling checkbox
        self.uniform_scale = tk.BooleanVar(value=True)
        tk.Checkbutton(root, text="Uniform scaling (same value for X, Y, Z)", 
                      variable=self.uniform_scale, command=self.toggle_uniform).grid(row=1, column=0, columnspan=3, pady=5)
        
        # Uniform scale entry (shown when checkbox is checked)
        tk.Label(root, text="Scale:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.uniform_value = tk.StringVar(value="1.0")
        self.uniform_entry = tk.Entry(root, textvariable=self.uniform_value, width=10)
        self.uniform_entry.grid(row=2, column=1, sticky="w", padx=10, pady=5)
        
        # Individual scale values (hidden by default)
        self.x_label = tk.Label(root, text="Scale X:")
        self.scale_x = tk.StringVar(value="1.0")
        self.x_entry = tk.Entry(root, textvariable=self.scale_x, width=10)
        
        self.y_label = tk.Label(root, text="Scale Y:")
        self.scale_y = tk.StringVar(value="1.0")
        self.y_entry = tk.Entry(root, textvariable=self.scale_y, width=10)
        
        self.z_label = tk.Label(root, text="Scale Z:")
        self.scale_z = tk.StringVar(value="1.0")
        self.z_entry = tk.Entry(root, textvariable=self.scale_z, width=10)
        
        # Output file
        tk.Label(root, text="Output .jm file:").grid(row=6, column=0, padx=10, pady=10, sticky="w")
        self.output_path = tk.StringVar()
        tk.Entry(root, textvariable=self.output_path, width=40).grid(row=6, column=1, padx=10, pady=10)
        tk.Button(root, text="Browse", command=self.browse_output).grid(row=6, column=2, padx=10, pady=10)
        
        # Scale button
        tk.Button(root, text="Scale JM File", command=self.run_scale, bg="#4CAF50", fg="white", 
                 font=("Arial", 12, "bold"), width=20).grid(row=7, column=1, pady=20)
        
        # Initialize visibility
        self.toggle_uniform()
    
    def toggle_uniform(self):
        """Show/hide individual scale inputs based on checkbox"""
        if self.uniform_scale.get():
            # Show uniform, hide individual
            self.uniform_entry.grid(row=2, column=1, sticky="w", padx=10, pady=5)
            self.x_label.grid_forget()
            self.x_entry.grid_forget()
            self.y_label.grid_forget()
            self.y_entry.grid_forget()
            self.z_label.grid_forget()
            self.z_entry.grid_forget()
        else:
            # Hide uniform, show individual
            self.uniform_entry.grid_forget()
            self.x_label.grid(row=3, column=0, padx=10, pady=5, sticky="w")
            self.x_entry.grid(row=3, column=1, sticky="w", padx=10, pady=5)
            self.y_label.grid(row=4, column=0, padx=10, pady=5, sticky="w")
            self.y_entry.grid(row=4, column=1, sticky="w", padx=10, pady=5)
            self.z_label.grid(row=5, column=0, padx=10, pady=5, sticky="w")
            self.z_entry.grid(row=5, column=1, sticky="w", padx=10, pady=5)
    
    def browse_input(self):
        filename = filedialog.askopenfilename(
            title="Select input .jm file",
            filetypes=[("JM files", "*.jm"), ("All files", "*.*")]
        )
        if filename:
            self.input_path.set(filename)
            # Auto-suggest output filename
            base = os.path.splitext(filename)[0]
            self.output_path.set(f"{base}_scaled.jm")
    
    def browse_output(self):
        filename = filedialog.asksaveasfilename(
            title="Save scaled .jm file as",
            defaultextension=".jm",
            filetypes=[("JM files", "*.jm"), ("All files", "*.*")]
        )
        if filename:
            self.output_path.set(filename)
    
    def run_scale(self):
        # Validate inputs
        if not self.input_path.get():
            messagebox.showerror("Error", "Please select an input file")
            return
        
        if not self.output_path.get():
            messagebox.showerror("Error", "Please select an output file")
            return
        
        try:
            if self.uniform_scale.get():
                # Use uniform scaling
                scale = float(self.uniform_value.get())
                sx = sy = sz = scale
            else:
                # Use individual values
                sx = float(self.scale_x.get())
                sy = float(self.scale_y.get())
                sz = float(self.scale_z.get())
        except ValueError:
            messagebox.showerror("Error", "Scale values must be numbers")
            return
        
        # Run scaling
        success, message = scale_jm_file(
            self.input_path.get(),
            sx, sy, sz,
            self.output_path.get()
        )
        
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)

if __name__ == "__main__":
    root = tk.Tk()
    app = JMScalerGUI(root)
    root.mainloop()