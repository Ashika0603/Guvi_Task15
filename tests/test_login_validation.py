import pytest
from pages.loginpage import LoginPage
from utils.exceldata import get_test_data, write_result


@pytest.mark.parametrize("row,username,password", get_test_data())
def test_orangehrm_login(driver, row, username, password):
    try:
        #calling loginpage
        login = LoginPage(driver)
        login.login(username, password)
        #updating test result in sheet
        if login.successful_login():
            write_result(row, "PASSED")
            assert True
        else:
            write_result(row, "FAILED")
            assert False

    except AssertionError as e:
        #assertion error handling
        print(f"Error handling block: {e}")