from openpyxl import load_workbook
from pathlib import Path

def get_login_data():

   project_folder = Path(__file__).resolve().parents[1]

   excel_path = project_folder / "test_data" / "login_Data.xlsx"

   workbook = load_workbook(excel_path, data_only=True)
   
   sheet = workbook.active

   data = []

   for row in sheet.iter_rows(min_row=2, values_only=True):
       if all(value is not None for value in row):
           data.append(row)

   workbook.close()

   return data