# Members: name1, name2, name3 ...
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent   # folder of the script and the CSV files

# Problem 11
# Step 1: read the data and create the output folder
df = pd.read_csv(DATA / "students.csv")
out_dir = DATA / "output"
out_dir.mkdir(exist_ok=True)   # exist_ok=True: no error if the folder already exists

# Step 2: CSV, save without the index, read back, compare
df.to_csv(out_dir / "students_copy.csv", index=False)
back = pd.read_csv(out_dir / "students_copy.csv")
print("CSV identical :", back.equals(df))

# Step 3: Excel with two sheets
by_major = df.groupby("major")["gpa"].mean().round(2)
with pd.ExcelWriter(out_dir / "students.xlsx") as writer:
    df.to_excel(writer, sheet_name="all", index=False)
    by_major.to_excel(writer, sheet_name="by_major")

sheets = pd.read_excel(out_dir / "students.xlsx", sheet_name=None)  # dict of all sheets
print("Sheets :", list(sheets))
print("Excel identical:", sheets["all"].equals(df))

# Step 4: JSON, one record per student
honours = df[df["gpa"] >= 3.7]
honours.to_json(out_dir / "honours.json", orient="records", indent=2)
print("From JSON:", pd.read_json(out_dir / "honours.json")["name"].tolist())

# Step 5: CSV saved WITH the index
df.to_csv(out_dir / "with_index.csv")
print(pd.read_csv(out_dir / "with_index.csv").columns.tolist()[:3])
 
""" - Where does Unnamed: 0 come from? 
      From the saved index. Avoid it with index=False, or read the file with index_col=0.
    - JSON vs CSV? 
      JSON repeats the column name in every record ("name": "Sophea"), 
      so it is longer but self-explanatory. CSV writes the names once in the header, 
      so it is shorter and simpler.
    - Why DATA / "students.csv"? 
      A bare "students.csv" is searched in the current working directory, 
      which changes depending on where VS Code runs the script. 
      Path(__file__).parent is always the script's own folder.
"""
# Problem 12
import sales_utils as su

sales = su.load_sales(DATA / "sales.csv")
print(sales)
print(su.total_by_product(sales))
print("Best seller:", su.best_seller(sales))

# """ - When is the self-test printed? 
#       Only when you run sales_utils.py itself, not when the main script imports it.
#     - Module moved to another folder? 
#       ModuleNotFoundError: No module named 'sales_utils', because Python can't find the file.
#     - Why use a module? 
#       The code is reusable, the main script stays short, bugs are fixed in one place, 
#       and the functions can be tested separately.
# """