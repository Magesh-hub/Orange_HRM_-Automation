import pytest
from pages.login_page import LoginPage
from utils.excel_utils import read_test_data, write_result

@pytest.mark.parametrize("row,test_id,username,password,tester",
                         read_test_data("testdata.xlsx")[2])
def test_login(driver, row, test_id, username, password, tester):
    workbook, sheet, _ = read_test_data("testdata.xlsx")

    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page = LoginPage(driver)
    login_page.login(username, password)

    result = "Pass" if login_page.is_login_successful() else "Fail"
    write_result(sheet, row, result)
    workbook.save("testdata.xlsx")

    assert result == "Pass"
