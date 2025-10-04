import openpyxl


class HomePageData:
    test_Homepage_Data = [
        {"aura_username": "qastaging2@beinex.com", "aura_password": "Qatest@123", "major_process": "Vendor Management",
         "model": "vendormaster"}]

    @staticmethod
    def getTestData(test_case_name):
        Dict = {}
        book = openpyxl.load_workbook("D:\\PYTHON\\PythonFile\\Pythonexceldemo1.xlsx")
        sheet = book.active
        for i in range(1, sheet.max_row + 1):  # to get row
            if sheet.cell(row=i, column=1).value == test_case_name:
                for j in range(2, sheet.max_column + 1):  # to get coloumn
                    Dict[sheet.cell(row=1, column=j).value] = sheet.cell(row=i, column=j).value
        return [Dict]
