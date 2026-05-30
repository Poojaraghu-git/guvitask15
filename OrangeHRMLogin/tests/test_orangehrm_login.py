import pytest

from conftest import logger
from page_object.home_page import HomePage
from page_object.login_page import LoginPage
from utilities.excel_helper import ExcelHelper


class test_orangehrm_login:

    @pytest.mark.parametrize("data", ExcelHelper.get_all_test_data(file_path="C:\\Users\\pooja\\PycharmProjects\\OrangeHRMLogin\\test_data\\test_data.xlsx",
        sheet_name="login_test_data"))
    def test_orangehrm_login_is_successful(self,driver,data):
        home_page =HomePage(driver)

        logger.info(f"Test Data is {data}")
        home_page.enter_username(data["Username"])
        logger.info(f"Entered Username is {data['Username']}")
        home_page.enter_password(data["Password"])
        logger.info(f"Entered Password is {data['Password']}")
        home_page.click_login("Login")
        login_page = LoginPage(driver)
        dashboard_text = login_page.login_dashboard_header()

        if "Dashboard" in dashboard_text:
            result = "Passed"
        else:
            result = "Failed"

        results = {
                    "TC_001": "Passed",
                    "TC_002": "Failed",
                    "TC_003": "Passed",
                    "TC_004": "Failed",
                    "TC_005": "Passed",
                }

        ExcelHelper.write_all_test_results(
            "C:\\Users\\pooja\\PycharmProjects\\OrangeHRMLogin\\test_data\\test_data.xlsx",
            "login_test_data",
            results)
        assert result == "Passed" ,"Dashboard data not matched"



