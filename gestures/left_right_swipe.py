import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

desired_caps = dict(
    platformName = 'Android',
    deviceName = 'Vivo I2202',
    udid = '13964627280007G',
    appPackage='com.code2lead.kwad',
    appActivity='com.code2lead.kwad.MainActivity',
    automationName='UiAutomator2',
    app='/Users/sy-user/Downloads/Android_Demo_App.apk'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://127.0.0.1:4723',options=capabilities_option)

wait = WebDriverWait(driver, 25, poll_frequency=1,
                     ignored_exceptions=[ElementNotVisibleException, ElementNotSelectableException,
                                         NoSuchElementException])

# ✅ Click on "TAB ACTIVITY"
ele = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'text("TAB ACTIVITY")')))
ele.click()

# ✅ Get screen size
device_size = driver.get_window_size()
width = device_size['width']
height = device_size['height']
print(f"Device Width and Height: {device_size}")

# ✅ Right to Left Swipe using screen coordinates
driver.execute_script("mobile: swipeGesture", {
    "left": int(width * 0.8),
    "top": int(height * 0.5),
    "width": int(width * 0.2),
    "height": int(height * 0.01),
    "direction": "left",
    "percent": 0.98
})
time.sleep(2)

# ✅ Left to Right Swipe using screen coordinates
driver.execute_script("mobile: swipeGesture", {
    "left": int(width * 0.1),
    "top": int(height * 0.5),
    "width": int(width * 0.8),
    "height": int(height * 0.01),
    "direction": "right",
    "percent": 0.98
})

time.sleep(2)
driver.quit()
