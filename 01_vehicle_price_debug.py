# -----------------------------------
# Introduction
#










import tkinter as tk
from tkinter import font
import re

class VehiclePriceDebugApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vehicle Price Debugger")
        self.root.geometry("450x920")
        
        # UI Colors
        self.bg_color = "#49c5ed"  
        self.text_color = "#222222"
        self.footer_bg = "#6ab9d6" 
        self.root.configure(bg=self.bg_color)

        self.header_font = font.Font(family="Verdana", size=12, weight="bold")
        self.label_font = font.Font(family="Consolas", size=10, weight="bold")
        self.italic_font = font.Font(family="Consolas", size=10, slant="italic")

        # Logic Variables - CHANGED: Start as True
        self.is_collapsed = True
        self.fr_var = tk.StringVar(value="£410.57")
        self.sr_var = tk.StringVar(value="£26.70")
        self.mc_vars = []
        
        # Display/Calc Variables
        self.mc_display_var = tk.StringVar()
        self.tmc_display_var = tk.StringVar()
        self.cc_tax_var = tk.StringVar(value="£56.18")
        self.allowance_var = tk.StringVar(value="£1,666.67")
        self.bev_allowance_var = tk.StringVar(value="£0.00")
        self.s_offer_var = tk.StringVar(value="False")
        self.traded_mcg_var = tk.StringVar(value="£-250.00")

        self.container = tk.Frame(root, bg=self.bg_color, padx=15, pady=10)
        self.container.pack(fill="both", expand=True)

        self.setup_ui()
        self.update_calculations()

    def toggle_section(self, event=None):
        if self.is_collapsed:
            self.debug_body.pack(after=self.header_frame, fill="x")
            self.toggle_label.config(text="▼ PRICE DEBUG")
            self.is_collapsed = False
        else:
            self.debug_body.pack_forget()
            self.toggle_label.config(text="▶ PRICE DEBUG (Open to see the full price breakdown)")
            self.is_collapsed = True

    def clean_currency(self, value):
        try:
            cleaned = re.sub(r'[^\d.-]', '', str(value))
            return float(cleaned) if cleaned else 0.0
        except ValueError:
            return 0.0

    def update_calculations(self, *args):
        total_mc = sum(self.clean_currency(var.get()) for var in self.mc_vars)
        cc_tax_val = self.clean_currency(self.cc_tax_var.get())
        tmc_val = total_mc + cc_tax_val
        self.mc_display_var.set(f"£{total_mc:,.2f}")
        self.tmc_display_var.set(f"£{tmc_val:,.2f}")

    def add_line(self, parent, color="#222222", padding=8):
        tk.Frame(parent, height=1, bg=color).pack(fill="x", pady=padding)

    def create_row(self, parent, label_text, default_val=None, var=None, editable=True, track_for_mc=False, is_dropdown=False):
        row_frame = tk.Frame(parent, bg=parent.cget('bg'))
        row_frame.pack(fill="x", pady=2)
        tk.Label(row_frame, text=label_text, font=self.label_font, 
                 bg=parent.cget('bg'), fg=self.text_color, anchor="w").pack(side="left")
        
        if not var: var = tk.StringVar(value=default_val)

        if editable:
            if is_dropdown:
                dropdown = tk.OptionMenu(row_frame, var, "True", "False")
                dropdown.config(font=self.label_font, bg=parent.cget('bg'), fg=self.text_color, relief="flat", highlightthickness=0, width=15)
                dropdown.pack(side="right")
            else:
                entry = tk.Entry(row_frame, textvariable=var, font=self.label_font, bg=parent.cget('bg'), fg=self.text_color, justify="right", width=20, relief="flat", highlightthickness=1)
                entry.pack(side="right")
            var.trace_add("write", self.update_calculations)
            if track_for_mc: self.mc_vars.append(var)
        else:
            lbl = tk.Label(row_frame, font=self.label_font, bg=parent.cget('bg'), fg=self.text_color, anchor="e")
            def refresh_label(*args, l=lbl, v=var, d=default_val):
                val_text = v.get() if v else d
                l.config(text=val_text, fg="#b30000" if "-" in str(val_text) else self.text_color)
            if isinstance(var, tk.StringVar):
                var.trace_add("write", refresh_label)
                refresh_label()
            else:
                lbl.config(text=default_val)
            lbl.pack(side="right")
        return var

    def setup_ui(self):
        # 1. Header
        self.header_frame = tk.Frame(self.container, bg=self.bg_color, cursor="hand2")
        self.header_frame.pack(fill="x")
        self.header_frame.bind("<Button-1>", self.toggle_section)
        
        # CHANGED: Label text starts with Play icon
        self.toggle_label = tk.Label(self.header_frame, text="▶ PRICE DEBUG (Open to see the full price breakdown)", font=self.header_font, bg=self.bg_color, fg=self.text_color, anchor="w")
        self.toggle_label.pack(side="left", fill="x")
        self.toggle_label.bind("<Button-1>", self.toggle_section)

        # 2. COLLAPSIBLE BODY
        self.debug_body = tk.Frame(self.container, bg=self.bg_color)
        # REMOVED: self.debug_body.pack(fill="x") -- We don't pack it yet so it starts hidden

        self.add_line(self.debug_body)
        tk.Label(self.debug_body, text="Data feed figures", font=self.italic_font, bg=self.bg_color).pack(anchor="w")
        self.create_row(self.debug_body, "FR:", var=self.fr_var, editable=False)
        self.create_row(self.debug_body, "SR:", var=self.sr_var, editable=False)
        self.create_row(self.debug_body, "OptFactor:", default_val="1.00", editable=False)
        
        self.add_line(self.debug_body)
        tk.Label(self.debug_body, text="Business Contact Hire Analysis", font=self.italic_font, bg=self.bg_color).pack(anchor="w")
        self.create_row(self.debug_body, "FR:", var=self.fr_var, track_for_mc=True) 
        self.create_row(self.debug_body, "SR:", var=self.sr_var, track_for_mc=True)
        
        fields = [("FuelCostIncVAT:", "£0.00"), ("VAT Adj:", "£0.00"), ("Employer Cont:", "£0.00"), 
                  ("Road Ins:", "£0.00"), ("NI:", "£18.73"), ("ETI:", "£0.00"), 
                  ("Admin fee:", "77.00"), ("Charger fee:", "£0.00"), ("Commission:", "£0.00"), 
                  ("Charging cost:", "£0.00"), ("Corp Tax Adj:", "£0.00")]
        for k, v in fields:
            self.create_row(self.debug_body, k, default_val=v, track_for_mc=True)

        self.create_row(self.debug_body, "NI Share:", default_val="--")
        self.create_row(self.debug_body, "PAYE Saving:", default_val="--")
        self.create_row(self.debug_body, "NI Saving:", default_val="--")
        self.create_row(self.debug_body, "Excess Mile:", default_val="£0.12")
        self.create_row(self.debug_body, "S Offer:", var=self.s_offer_var, editable=True, is_dropdown=True)
        
        totals_inner = tk.Frame(self.debug_body, bg=self.footer_bg, padx=10, pady=5)
        totals_inner.pack(fill="x", pady=5)
        self.create_row(totals_inner, "MC:", var=self.mc_display_var, editable=False)
        self.create_row(totals_inner, "CC Tax:", var=self.cc_tax_var, editable=True)
        self.add_line(totals_inner, color="#222222", padding=5)
        self.create_row(totals_inner, "TMC:", var=self.tmc_display_var, editable=False)
        self.create_row(totals_inner, "Allowance:", var=self.allowance_var, editable=True)
        self.create_row(totals_inner, "BEV Allowance:", var=self.bev_allowance_var, editable=True)
        self.create_row(totals_inner, "Traded MCG:", var=self.traded_mcg_var, editable=True)
        
        self.add_line(self.debug_body)

        # 3. PERMANENT FOOTER
        self.traded_footer = tk.Frame(self.container, bg=self.footer_bg, padx=10, pady=10)
        self.traded_footer.pack(fill="x")
        self.create_row(self.traded_footer, "Traded MC:", var=self.mc_display_var, editable=False)
        self.create_row(self.traded_footer, "Traded CC Tax:", var=self.cc_tax_var, editable=False)
        self.create_row(self.traded_footer, "Traded TMC:", var=self.tmc_display_var, editable=False)

if __name__ == "__main__":
    root = tk.Tk()
    app = VehiclePriceDebugApp(root)
    root.mainloop()