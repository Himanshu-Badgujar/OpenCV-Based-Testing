import subprocess
import time
import pyautogui
import pytest

STEAM_PATH = r"C:\Program Files (x86)\Steam\Steam.exe"
LOGIN_IMAGE = "opencv/templates/loginScreen.png"


@pytest.fixture(scope="session", autouse=True)
def launch_steam():
    # Launch Steam
    subprocess.Popen(STEAM_PATH)
    time.sleep(5)

    # Validate Steam login screen
    if pyautogui.locateOnScreen(LOGIN_IMAGE, confidence=0.8):
        print("Steam opened successfully!")
    else:
        pytest.exit("Failed to open Steam!", returncode=1)

    yield