import allure
from opencv.opencv import OpenCV
from utility.logger import get_logger

logger = get_logger("TestAccountLogin")

@allure.feature("Account - Honey Badger")
@allure.story("Verify account login workflow for Honey Badger")
@allure.severity(allure.severity_level.CRITICAL)

def test_account_login():
    with allure.step("Start account login test"):
        logger.info("Starting account login test")

    with allure.step("Load account login template - accountLogin.png"):
        locator_account_login = OpenCV.load_template(path= "opencv/templates/accountLogin.png")

    with allure.step("Navigate to account login template - accountLogin.png"):
        x, y = OpenCV.navigate_to_template(locator = locator_account_login)

    with allure.step("Click on account login template - accountLogin.png"):
        OpenCV.click_locator(x,y)

    with allure.step("Start verification phase"):
        logger.info("Starting verification phase")

    with allure.step("Load my account template"):
        my_account = OpenCV.load_template(path= "opencv/templates/myAccount.png")

    with allure.step("Verify my account screen is visible"):
        result = OpenCV.is_template_present(my_account)
        assert result, "myAccount.png is not visible on screen."

    with allure.step("Account login test passed"):
        logger.info("Account login test passed")