import tkinter as tk
import os
import pandas as pd
from graph import Graph

class ControlPanel:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Control Panel")
        self.root.geometry("900x600")
        self.root.configure(bg="#2c3e50")
        self.frame = tk.Frame(self.root, bg="#2c3e50")
        self.frame.pack(expand=True)
        self.year = False
        self.main()

    def main(self):
        self.clear_screen()
        label_text = "Sort By Year" if self.year else "Sort Data Control Panel"
        label = tk.Label(self.frame, text=label_text, bg="#2c3e50", fg="white", font=("Helvetica", 50))
        label.pack(pady=20)

        if not self.year:
            button1 = tk.Button(self.frame, text="By Agency", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=self.sort_by_agency)
            button1.pack(side="left", padx=10, pady=20)
        button2 = tk.Button(self.frame, text="By Agency Category", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=self.sort_by_agency_category)
        button3 = tk.Button(self.frame, text="By Agency Category Description", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=self.sort_by_agency_category_description)
        button2.pack(side="left", padx=10, pady=20)
        button3.pack(side="left", padx=10, pady=20)
        if self.year:
            button5 = tk.Button(self.frame, text="By Agency Category Detail Description", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=self.sort_by_agency_category_detail_description)
            button5.pack(side="left", padx=10, pady=20)
            button4 = tk.Button(self.frame, text="Back", padx=20, pady=10, bg="#e74c3c", fg="white", relief="flat", command=lambda: self.year_back())
        else:
            button4 = tk.Button(self.frame, text="By Year", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=self.sort_by_year)
        button4.pack(side="left", padx=10, pady=20)

        self.root.mainloop()

    def sort_by_agency(self):
        Graph().by_agency()

    def sort_by_agency_category(self):
        while True:
            selected_agency = self.agency_screen(None)
            if self.year:
                Graph().by_year(selected_agency)
            else:
                Graph().by_agency_category(selected_agency)

    def sort_by_agency_category_description(self):
        agency = self.agency_screen(None)
        while True:
            category = self.agency_screen(agency)
            if self.year:
                Graph().by_year(agency, category)
            else:
                Graph().by_agency_category_description(agency, category)

    def sort_by_year(self):
        self.year = True
        self.clear_screen()
        self.main()

    def sort_by_agency_category_detail_description(self, agency=None):
        if not agency:
            agency = self.agency_screen(None)
        category = self.agency_screen(agency)
        while True:
            detail_description = self.agency_screen(agency, category)
            if self.year:
                Graph().by_year(agency, category, detail_description)
            else:
                Graph().by_agency_category_description(agency, category, detail_description)

    def agency_screen(self, agency_for_categories=None, category_for_detail_description=None):
        def button_clicked(agency, button):
            nonlocal selected_agency, clicked
            selected_agency = agency
            clicked = True
            button.config(bg="yellow", fg="black", text="Loading...")
            self.root.update()
        self.clear_screen()
        if not agency_for_categories and not category_for_detail_description:
            agencies = Graph().df['Agency Name'].unique()
        elif not category_for_detail_description:
            agencies = Graph().df[Graph().df['Agency Name'] == agency_for_categories]['Category Description'].unique()
        else:
            agencies = Graph().df[(Graph().df['Agency Name'] == agency_for_categories) & (Graph().df['Category Description'] == category_for_detail_description)]['Detail Description'].unique()
        selected_agency = None
        clicked = False
        for i, agency in enumerate(agencies):
            button = tk.Button(self.frame, text=agency, padx=20, pady=10, bg="#3498db", fg="white", relief="flat")
            button.config(command=lambda agency=agency, button=button: button_clicked(agency, button))
            button.grid(row=i // 3, column=i % 3, padx=10, pady=10, sticky='nsew')
        back_button = tk.Button(self.frame, text="Back", padx=20, pady=10, bg="#e74c3c", fg="white", relief="flat", command=lambda: self.back(agency_for_categories, category_for_detail_description))
        back_button.grid(row=len(agencies) // 3, column=1, padx=10, pady=10, sticky='nsew')
        for i in range(3):
            self.frame.grid_columnconfigure(i, weight=1)
        while not clicked:
            self.root.update()
        return selected_agency

    def clear_screen(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

    def back(self, category_screen=None, detail_description_screen=None):
        self.clear_screen()
        if not category_screen and not detail_description_screen:
            self.main()
        elif detail_description_screen:
            self.sort_by_agency_category_detail_description(category_screen)
        else:
            self.sort_by_agency_category_description()

    def year_back(self):
        self.year = False
        self.clear_screen()
        self.main()