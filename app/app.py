import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

class GarageInventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Garage Inventory System")
        self.root.geometry("800x600")
        self.root.option_add("*Font", "Helvetica 10")

        # Style configuration
        style = ttk.Style(self.root)
        style.theme_use("clam") # Options: clam, alt, default, classic

        # Colors
        style.configure("TFrame", background="#f0f0f0")
        style.configure("TLabel", background="#f0f0f0", font=("Helvetica", 11))
        style.configure("TButton", background="#e0e0e0", font=("Helvetica", 10, "bold"))
        style.configure("Treeview", 
                        background="white", 
                        fieldbackground="white", 
                        foreground="black",
                        rowheight=25)
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"))
        style.map("TButton", background=[("active", "#d0d0d0")])

        # --- Main Frames ---
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        input_frame = ttk.Frame(main_frame, padding="10")
        input_frame.pack(fill=tk.X, pady=5)

        tree_frame = ttk.Frame(main_frame, padding="10")
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        button_frame = ttk.Frame(main_frame, padding="10")
        button_frame.pack(fill=tk.X, pady=5)

        # --- Input Widgets ---
        ttk.Label(input_frame, text="Item Name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.name_entry = ttk.Entry(input_frame, width=30)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Quantity:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.quantity_entry = ttk.Entry(input_frame, width=10)
        self.quantity_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        ttk.Label(input_frame, text="Description:").grid(row=2, column=0, padx=5, pady=5, sticky="nw")
        self.description_text = tk.Text(input_frame, height=4, width=40, font=("Helvetica", 10))
        self.description_text.grid(row=2, column=1, columnspan=2, padx=5, pady=5, sticky="ew")
        
        input_frame.grid_columnconfigure(1, weight=1)

        # --- Action Buttons for Input ---
        add_button = ttk.Button(input_frame, text="Add Item", command=self.add_item)
        add_button.grid(row=3, column=1, padx=5, pady=10, sticky="e")

        # --- Inventory Display ---
        self.tree = ttk.Treeview(tree_frame, columns=("Name", "Quantity", "Description"), show="headings", selectmode="extended")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Quantity", text="Quantity")
        self.tree.heading("Description", text="Description")

        self.tree.column("Name", width=200)
        self.tree.column("Quantity", width=100, anchor="center")
        self.tree.column("Description", width=400)

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # --- Main Action Buttons ---
        remove_button = ttk.Button(button_frame, text="Remove Selected", command=self.remove_item)
        remove_button.pack(side=tk.LEFT, padx=5)

        export_button = ttk.Button(button_frame, text="Export to CSV", command=self.export_csv)
        export_button.pack(side=tk.RIGHT, padx=5)

    def add_item(self):
        name = self.name_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()
        description = self.description_text.get("1.0", tk.END).strip()

        if not name:
            messagebox.showerror("Error", "Item Name cannot be empty.")
            return

        try:
            quantity = int(quantity_str)
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a valid integer.")
            return
        
        if quantity < 0:
            messagebox.showerror("Error", "Quantity cannot be negative.")
            return

        self.tree.insert("", tk.END, values=(name, quantity, description))

        # Clear input fields
        self.name_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
        self.description_text.delete("1.0", tk.END)
        self.name_entry.focus_set()

    def remove_item(self):
        selected_items = self.tree.selection()
        if not selected_items:
            messagebox.showinfo("Information", "Please select one or more items to remove.")
            return

        if messagebox.askyesno("Confirm Deletion", "Are you sure you want to remove the selected item(s)?"):
            for item in selected_items:
                self.tree.delete(item)

    def export_csv(self):
        if not self.tree.get_children():
            messagebox.showinfo("Information", "Inventory is empty. Nothing to export.")
            return
            
        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Save Inventory As"
        )

        if not file_path:
            return

        try:
            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                # Write header
                writer.writerow(["Name", "Quantity", "Description"])
                # Write data
                for item_id in self.tree.get_children():
                    item_values = self.tree.item(item_id, "values")
                    writer.writerow(item_values)
            messagebox.showinfo("Success", f"Inventory successfully exported to {file_path}")
        except IOError as e:
            messagebox.showerror("Export Error", f"Failed to save file: {e}")

if __name__ == "__main__":
    app_root = tk.Tk()
    app = GarageInventoryApp(app_root)
    app_root.mainloop()
