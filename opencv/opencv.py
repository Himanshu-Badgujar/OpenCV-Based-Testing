import time
import cv2
import pyautogui
import numpy as np
from utility.logger import get_logger

logger = get_logger("OpenCV")

class OpenCV:

    @staticmethod
    def load_template(path: str):
        logger.info(f"Loading template: {path}")
        logger.info(f"Reading template: {path}")
        template = cv2.imread(path)

        if template is None:
            logger.error(f"Template not found: {path}")
            raise FileNotFoundError(f"Template image not found: {path}")

        logger.info(f"Converting template: {path} into numpy array")
        template_np = np.array(template)

        logger.info(f"Converting numpy array into grayscale array")
        template_gray = cv2.cvtColor(template_np, cv2.COLOR_BGR2GRAY)

        return template_gray

    @staticmethod
    def navigate_to_template(locator, timeout = 15, confidence=0.8, interval=0.5):
        logger.info("Waiting for template to appear on screen")

        start_time = time.time()
        while time.time() - start_time < timeout:

            logger.info(f"Taking live screenshot of a screen.")
            screenshot = pyautogui.screenshot()

            logger.info(f"Converting screenshot into numpy array")
            screenshot_np = np.array(screenshot)

            logger.info(f"Converting numpy array into grayscale array")
            screenshot_gray = cv2.cvtColor(screenshot_np, cv2.COLOR_BGR2GRAY)

            logger.info(f"Locating template within grayscale array")
            result = cv2.matchTemplate(screenshot_gray, locator, cv2.TM_CCOEFF_NORMED)

            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            logger.info(f"Current confidence: {max_val:.3f}")

            if max_val >= confidence:
                logger.info(f"Template found with confidence {max_val:.3f}")
                time.sleep(2)
                return max_loc

            time.sleep(interval)

        logger.error("Template not found within timeout")
        raise TimeoutError("Template not found within timeout")

    @staticmethod
    def is_template_present(locator, timeout = 15, confidence=0.8, interval=0.5):
        logger.info("Waiting for template to appear on screen")

        start_time = time.time()
        while time.time() - start_time < timeout:

            logger.info(f"Taking live screenshot of a screen.")
            screenshot = pyautogui.screenshot()

            logger.info(f"Converting screenshot into numpy array")
            screenshot_np = np.array(screenshot)

            logger.info(f"Converting numpy array into grayscale array")
            screenshot_gray = cv2.cvtColor(screenshot_np, cv2.COLOR_BGR2GRAY)

            logger.info(f"Locating template within grayscale array")
            result = cv2.matchTemplate(screenshot_gray, locator, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

            logger.info(f"Current confidence: {max_val:.3f}")

            if max_val >= confidence:
                logger.info(f"Template found with confidence {max_val:.3f}")
                return True

            time.sleep(interval)

        logger.error("Locator not found within timeout")
        return False

    @staticmethod
    def click_locator(x:int, y:int):
        logger.info(f"Clicking at ({x}, {y})")
        pyautogui.click(x + 10, y + 10)