# -----------------------------------
# Introduction
#
# Our company CarReward provides Company Cars for Employees. We help Employees choose the right car with the right technology reflecting the Employer's Company Car policy. CarReward Limited provides a self-service technology platform to provide company cars to your clients, supported by industry leading figures in both the fleet management and company car tax industries.
#
#
# -----------------------------------
# Design Section
#
# Figma link 
# https://www.figma.com/proto/5mD3QTES8jCvC3ZdfCl5Gq/IFCSP-Summative-Assignment-2?node-id=0-1&t=UmqOSYFMFb8LnE9n-1
# 
# 
# 
# 






import tkinter as tk
from tkinter import ttk

class CarContractApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vehicle Selection")
        self.root.geometry("1000x700")
        self.root.configure(bg="white")

        # Configure Style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Make comboboxes white and clean
        self.style.configure("TCombobox", 
                             fieldbackground="white", 
                             background="white", 
                             bordercolor="#d1d9e0", 
                             lightcolor="white", 
                             darkcolor="white")
        
        self.create_widgets()

    def create_widgets(self):
        # --- SECTION 1: YOU & YOUR CONTRACT BOX ---
        # This acts as the outer container (the "box")
        section1_box = tk.Frame(self.root, bg="white", highlightbackground="#d1d9e0", highlightthickness=1)
        section1_box.pack(fill="x", padx=20, pady=20)

        # Header Title inside the box
        header1 = tk.Label(section1_box, text="You & Your Contract ...", font=("Arial", 12), 
                          bg="white", fg="#333", anchor="w", padx=10, pady=10)
        header1.pack(fill="x")

        # Container for the grid of dropdowns inside the box
        grid_container1 = tk.Frame(section1_box, bg="white", padx=15, pady=10)
        grid_container1.pack(fill="x")

        # Row 1: 4 Dropdowns
        row1 = tk.Frame(grid_container1, bg="white")
        row1.pack(fill="x", pady=5)
        self.add_dropdown(row1, "Country", ["England, Wales or NI", "Scotland"], "England, Wales or NI", 0)
        self.add_dropdown(row1, "Personal tax rate", ["20%", "40%", "45%", "60%"], "40%", 1)
        self.add_dropdown(row1, "Contract length", ["12 Months", "24 Months", "36 Months","48 Months"], "24 Months", 2)
        self.add_dropdown(row1, "Annual mileage", ["5,000 Miles", "8,000 Miles", "10,000 Miles", "12,000 Miles", "15,000 Miles", "20,000 Miles"], "5,000 Miles", 3)

        # Row 2: Wide Charger Dropdown
        row2 = tk.Frame(grid_container1, bg="white")
        row2.pack(fill="x", pady=10)
        self.add_dropdown(row2, "Charger", ["None", "Charger 1", "Charger 2"], "None", 0)

        # --- SECTION 2: YOUR CAR BOX ---
        section2_box = tk.Frame(self.root, bg="white", highlightbackground="#d1d9e0", highlightthickness=1)
        section2_box.pack(fill="x", padx=20, pady=10)

        header2 = tk.Label(section2_box, text="Your Car ...", font=("Arial", 12), 
                          bg="white", fg="#333", anchor="w", padx=10, pady=10)
        header2.pack(fill="x")

        grid_container2 = tk.Frame(section2_box, bg="white", padx=15, pady=10)
        grid_container2.pack(fill="x")

        # Car Grid Row 1
        car_row1 = tk.Frame(grid_container2, bg="white")
        car_row1.pack(fill="x", pady=5)
        self.add_dropdown(car_row1, "Type of car", ["Convertible", "Coupe", "Estate", "Hatchback", "People Carrier", "Saloon", "Sports", "4x4"], "Type of car", 0)
        self.add_dropdown(car_row1, "Make", ["Tesla", "Audi"], "Make", 1)
        self.add_dropdown(car_row1, "Model", ["Select a make"], "Please select a make", 2)
        self.add_dropdown(car_row1, "Electric range", ["200+", "300+"], "Electric range", 3)

        # Car Grid Row 2
        car_row2 = tk.Frame(grid_container2, bg="white")
        car_row2.pack(fill="x", pady=5)
        self.add_dropdown(car_row2, "Fuel type", ["Electric", "Petrol"], "Fuel type", 0)
        self.add_dropdown(car_row2, "Gearbox", ["Automatic", "Manual"], "Gearbox", 1)
        self.add_dropdown(car_row2, "Doors", ["3", "5"], "Doors", 2)
        self.add_dropdown(car_row2, "Seats", ["2", "4", "5"], "Seats", 3)

    def add_dropdown(self, parent, label_text, values, default, col):
        """Helper to create the bordered input fields inside the boxes"""
        container = tk.Frame(parent, bg="white", highlightbackground="#d1d9e0", 
                            highlightthickness=1, padx=8, pady=4)
        container.grid(row=0, column=col, padx=5, sticky="ew")
        parent.grid_columnconfigure(col, weight=1)

        lbl = tk.Label(container, text=label_text, font=("Arial", 8), 
                      fg="#888", bg="white", anchor="w")
        lbl.pack(fill="x")

        combo = ttk.Combobox(container, values=values, state="readonly")
        combo.set(default)
        combo.pack(fill="x")

if __name__ == "__main__":
    root = tk.Tk()
    app = CarContractApp(root)
    root.mainloop()


    