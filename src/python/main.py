import tkinter as tk
import subprocess
import os
import pandas as pd
from graph import Graph

def main():
    df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))
    root = tk.Tk()
    root.title("Hello, World!")
    root.geometry("900x600")
    root.configure(bg="#2c3e50")  

    frame = tk.Frame(root, bg="#2c3e50")
    frame.pack(expand=True)

    label = tk.Label(frame, text="Sort Data", bg="#2c3e50", fg="white", font=("Helvetica", 50))
    label.pack(pady=20)

    button1 = tk.Button(frame, text="By Agency", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=sort_by_agency)
    button2 = tk.Button(frame, text="By Agency Category", padx=20, pady=10, bg="#3498db", fg="white", relief="flat", command=sort_by_agency_category)
    button3 = tk.Button(frame, text="By Agency Category Description", padx=20, pady=10, bg="#3498db", fg="white", relief="flat",command=sort_by_agency_category_description)
    button4 = tk.Button(frame, text="By Year", padx=20, pady=10, bg="#3498db", fg="white", relief="flat")

    button1.pack(side="left", padx=10, pady=20)
    button2.pack(side="left", padx=10, pady=20)
    button3.pack(side="left", padx=10, pady=20)
    button4.pack(side="left", padx=10, pady=20)

    root.mainloop()

def sort_by_agency():
    subprocess.run(["python", os.path.join(os.path.dirname(__file__), "spending_by_agency.py")])

def sort_by_agency_category():
    Graph().by_agency_category('SOCIAL SERVICES')

def sort_by_agency_category_description():
    Graph().by_agency_category_description('SOCIAL SERVICES', 'PROGRAM DISTRIBUTIONS')

def sort_by_year():
    pass

if __name__ == "__main__":
    main()