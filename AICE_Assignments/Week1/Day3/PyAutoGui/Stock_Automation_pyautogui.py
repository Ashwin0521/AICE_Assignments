# pip install pyautogui
# pip install pygetwindow
# pip install opencv-python
# pip install pillow

import os
import glob
import time
import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

URL = 'https://www.nseindia.in/market-data/top-gainers-losers'
DOWNLOAD_DIRS = [
    r"C:\Users\Ashwin.Mohana\Downloads",
    r"C:\Users\Ashwin.Mohana\OneDrive\Downloads",
    r"C:\Users\Ashwin.Mohana\OneDrive - Odessa Inc\Downloads",
]
DOWNLOAD_ICON = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'download_icon.png')
ATTACH_ICON = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'attach_icon.png')
BROWSE_THIS_PC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'browse_this_pc.png')

MAIL_TO = 'ashwinspart@gamil.com'
MAIL_SUBJECT = "Today's Stock gainers"


def open_chrome():
    pyautogui.hotkey('win', 'd')
    time.sleep(1)
    pyautogui.hotkey('win', 's')
    time.sleep(1)
    pyautogui.typewrite('chrome', interval=0.05)
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(2)


def maximize_window():
    pyautogui.hotkey('alt', 'space')
    time.sleep(0.5)
    pyautogui.press('x')
    time.sleep(1)


def open_new_tab():
    pyautogui.hotkey('ctrl', 't')
    time.sleep(1)


def navigate_to(url):
    pyautogui.typewrite(url, interval=0.02)
    pyautogui.press('enter')
    time.sleep(6)


def find_on_screen(image_path, confidence=0.7, attempts=6, delay=1, center=True):
    locator = pyautogui.locateCenterOnScreen if center else pyautogui.locateOnScreen
    for _ in range(attempts):
        try:
            location = locator(image_path, confidence=confidence)
        except pyautogui.ImageNotFoundException:
            location = None
        if location is not None:
            return location
        time.sleep(delay)
    return None


def download_csv():
    location = find_on_screen(DOWNLOAD_ICON, confidence=0.7)
    if location is None:
        raise Exception('Download (.csv) button not found on screen')
    pyautogui.click(location)
    time.sleep(5)


def get_latest_downloaded_file(folders, pattern='*.csv'):
    files = []
    for folder in folders:
        files.extend(glob.glob(os.path.join(folder, pattern)))
    if not files:
        raise Exception('No downloaded csv file found in: ' + ', '.join(folders))
    return max(files, key=os.path.getctime)


def open_outlook():
    pyautogui.hotkey('win', 's')
    time.sleep(1)
    pyautogui.typewrite('outlook', interval=0.05)
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(5)
    maximize_window()


def compose_and_send_mail(to_address, subject, attachment_path):
    pyautogui.hotkey('ctrl', 'shift', 'm')
    time.sleep(2)
    maximize_window()

    pyautogui.typewrite(to_address, interval=0.02)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(0.5)
    pyautogui.press('tab')
    time.sleep(0.5)
    pyautogui.press('tab')
    time.sleep(0.5)

    pyautogui.typewrite(subject, interval=0.02)
    time.sleep(0.5)

    attach_box = find_on_screen(ATTACH_ICON, confidence=0.6, center=False)
    if attach_box is None:
        raise Exception('Attach File icon not found on screen')
    # click the dropdown arrow (right edge of the split button) to open the menu
    dropdown_point = (attach_box.left + attach_box.width - 5, attach_box.top + attach_box.height // 2)
    pyautogui.click(dropdown_point)
    time.sleep(1.5)

    browse_location = find_on_screen(BROWSE_THIS_PC, confidence=0.75, attempts=10, delay=1)
    if browse_location is None:
        debug_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'debug_menu.png')
        pyautogui.screenshot(debug_path)
        raise Exception(f'Browse This PC... option not found on screen. Saved {debug_path} for inspection')
    pyautogui.click(browse_location)
    time.sleep(2.5)

    pyautogui.typewrite(attachment_path, interval=0.02)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(3)

    pyautogui.hotkey('ctrl', 'enter')


if __name__ == '__main__':
    open_chrome()
    maximize_window()
    open_new_tab()
    navigate_to(URL)
    download_csv()

    csv_file = get_latest_downloaded_file(DOWNLOAD_DIRS)

    open_outlook()
    compose_and_send_mail(MAIL_TO, MAIL_SUBJECT, csv_file)
