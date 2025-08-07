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

# ✅ Use UiAutomator2Options for Appium 2.x
options = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

# ✅ Explicit wait
wait = WebDriverWait(
    driver, 25, poll_frequency=1,
    ignored_exceptions=[
        ElementNotVisibleException,
        ElementNotSelectableException,
        NoSuchElementException
    ]
)

# ✅ Click on "ScrollView"
ele = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'text("ScrollView")')))
ele.click()

# ✅ Get device screen size
device_size = driver.get_window_size()
width = device_size['width']
height = device_size['height']
print("Device Width and Height:", device_size)

# ✅ Bottom to Top swipe
driver.execute_script("mobile: swipeGesture", {
    "left": width // 2,
    "top": int(height * 0.8),
    "width": 1,
    "height": int(height * 0.2),
    "direction": "up",
    "percent": 0.9
})
time.sleep(2)

# ✅ Top to Bottom swipe
driver.execute_script("mobile: swipeGesture", {
    "left": width // 2,
    "top": int(height * 0.2),
    "width": 1,
    "height": int(height * 0.6),
    "direction": "down",
    "percent": 0.9
})

time.sleep(2)