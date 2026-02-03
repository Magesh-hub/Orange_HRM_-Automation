import openpyxl
from datetime import datetime

def read_test_data(file, sheet_name="LoginData"):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheet_name]
    data = []
    for row in range(2, sheet.max_row + 1):
        test_id = sheet.cell(row=row, column=1).value
        username = sheet.cell(row=row, column=2).value
        password = sheet.cell(row=row, column=3).value
        tester = sheet.cell(row=row, column=6).value
        data.append((row, test_id, username, password, tester))
    return workbook, sheet, data

def write_result(sheet, row, result):
    sheet.cell(row=row, column=7).value = result
    sheet.cell(row=row, column=4).value = datetime.now().date()
    sheet.cell(row=row, column=5).value = datetime.now().strftime("%H:%M:%S")
