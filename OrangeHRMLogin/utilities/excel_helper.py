from datetime import datetime

import openpyxl
from openpyxl import load_workbook


class ExcelHelper:

    @staticmethod
    def get_test_data(file_path , sheet_name , test_id):
        wb = load_workbook(file_path)
        sheet = wb[sheet_name]
        header = []

        for cell in sheet[1]:
            header.append(cell.value)

        test_data = {}
        for row in sheet.iter_rows(min_row=2, values_only=True):
            row_data = dict(zip(header, row))
            if row_data['Test ID'] == test_id:
                test_data = row_data
                break
        wb.close()
        return test_data

    @staticmethod
    def write_test_result(file_path , sheet_name , test_id  , result, tester="Pooja"):
        wb = openpyxl.load_workbook(file_path)
        sheet = wb[sheet_name]

        for row in sheet.iter_rows(min_row=2):
            if row[0].value == test_id:
                row[3].value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                row[4].value = tester
                row[5].value = result
                break
        wb.save(file_path)
        wb.close()


    @staticmethod
    def get_all_test_data(file_path , sheet_name ):
        wb = load_workbook(file_path)
        sheet = wb[sheet_name]
        header = [cell.value for cell in sheet[1]]

        all_data= []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            row_data = dict(zip(header, row))
            all_data.append(row_data)
        wb.close()
        return all_data

    @staticmethod
    def write_all_test_results(file_path, sheet_name, results, tester="Pooja"):

        wb = load_workbook(file_path)
        sheet = wb[sheet_name]
        """
        results should be a dictionary:
                {
                    "TC_001": "Passed",
                    "TC_002": "Failed",
                    "TC_003": "Passed",
                    "TC_004": "Failed",
                    "TC_005": "Passed",
                }
        """

        for row in sheet.iter_rows(min_row=2):
            test_id = row[0].value
            if test_id in results:
                row[3].value = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                row[4].value = tester
                row[5].value = results[test_id]

        wb.save(file_path)
        wb.close()
