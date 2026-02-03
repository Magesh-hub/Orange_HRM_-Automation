import openpyxl

def create_excel():
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "LoginData"

    headers = ["Test ID", "Username", "Password", "Date", "Time of Test", "Name of Tester", "Test Result"]
    sheet.append(headers)


    data = [
        [1, "Admin", "admin123", None, None, "KN", None],
        [2, "knmagesh", "mag123", None, None, "KN", None],
        [3, "magesh", "magesh123", None, None, "KN", None],

    ]

    for row in data:
        sheet.append(row)

    workbook.save("testdata.xlsx")
    print("Excel file 'testdata.xlsx' created successfully!")

if __name__ == "__main__":
    create_excel()
