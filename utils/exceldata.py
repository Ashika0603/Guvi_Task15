from openpyxl import load_workbook
from datetime import datetime
import openpyxl


def get_test_data():
    workbook = openpyxl.load_workbook("test_login_data.xlsx")
    sheet = workbook["Login_data"]
    data = []
    for row in range(2, sheet.max_row + 1):
        data.append((
            row,
            sheet.cell(row, 2).value,
            sheet.cell(row, 3).value
        ))
    workbook.close()
    return data

def write_result(row, result):
    workbook = load_workbook("test_login_data.xlsx")
    sheet = workbook["Login_data"]

    sheet.cell(row, 4).value = datetime.now().date().strftime("%Y-%m-%d")
    sheet.cell(row, 5).value = datetime.now().time().strftime("%H:%M:%S")
    sheet.cell(row, 7).value = result

    workbook.save("test_login_data.xlsx")
    workbook.close()