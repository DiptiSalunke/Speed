import openpyxl

from openpyxl import load_workbook
from datetime import datetime


@staticmethod
def getRowCount(file, sheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    return (sheet.max_row)

@staticmethod
def getColumnCount(file, sheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    return (sheet.max_column)

def readData(file, individualpanlist, rownum, columnno):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[individualpanlist]
    return sheet.cell(row=rownum, column=columnno).value

@staticmethod
def writeData(file, sheetName, rownum, columnno, data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    sheet.cell(row=rownum, column=columnno).value = data
    workbook.save(file)



@staticmethod
def get_unused_row_as_dict(file_path, sheet_name):
    wb = load_workbook(file_path)
    sheet = wb[sheet_name]

    headers = []
    max_col = sheet.max_column

    for col in range(1, max_col + 1):
        headers.append(sheet.cell(row=1, column=col).value)

    for row in range(2, sheet.max_row + 1):
        status = sheet.cell(row=row, column=max_col).value

        if status is None or status == "":
            data_dict = {}

            for col in range(1, max_col):
                key = headers[col - 1]
                value = sheet.cell(row=row, column=col).value
                data_dict[key] = value

            sheet.cell(row=row, column=max_col).value = "USED"
            wb.save(file_path)
            wb.close()

            return data_dict

    wb.close()
    return None


'''@staticmethod
def get_unused_row_data(file_path, sheet_name):
        """
        Returns first unused row data and marks it as USED.
        Assumes last column is Status column.
        """

        wb = load_workbook(file_path)
        sheet = wb[sheet_name]

        max_row = sheet.max_row
        max_col = sheet.max_column

        for row in range(2, max_row + 1):  # skipping header
            status_cell = sheet.cell(row=row, column=max_col).value

            if status_cell is None or status_cell == "":
                row_data = []

                for col in range(1, max_col):  # exclude Status column
                    row_data.append(sheet.cell(row=row, column=col).value)

                # Mark row as USED
                sheet.cell(row=row, column=max_col).value = "USED"
                wb.save(file_path)
                wb.close()

                return row_data

        wb.close()
        return None  # if no unused data found'''

'''def get_unused_test_data(file_path, sheet_name):
        """
        Reads first unused row (first column blank),
        returns row data as dictionary,
        and marks that row as USED.
        """

        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]

        headers = [cell.value for cell in sheet[1]]  # First row as header

        for row in sheet.iter_rows(min_row=2):  # Skip header

            first_cell = row[0]

        # Check if first column is blank
        if first_cell.value is None or str(first_cell.value).strip() == "":

            data = {}
            for i in range(1, len(row)):
                header = headers[i]
                value = row[i].value
                data[header] = value

            # Mark row as USED (or timestamp)
            first_cell.value = "USED"
            # Optional timestamp:
            # first_cell.value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            workbook.save(file_path)
            workbook.close()

            return data

    workbook.close()
    raise Exception("No unused test data available.")'''


'''def readData(file, sheetName, rownum, columnno):
    try:
        workbook = openpyxl.load_workbook(file)
        sheet = workbook[sheetName]
        return sheet.cell(row=rownum, column=columnno).value
    except FileNotFoundError:
        raise Exception(f"File not found: {file}")
    except KeyError:
        raise Exception(f"Sheet '{sheetName}' not found in {file}")'''