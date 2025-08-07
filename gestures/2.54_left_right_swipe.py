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
# Tap on TAB ACTIVITY
ele = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'text("TAB ACTIVITY")')))
ele.click()

# Swipe Right to Left
hometab = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'text("Home fragment")')))
time.sleep(2)
driver.execute_script("mobile: swipeGesture", {
    'elementId': hometab.id,
    'direction': 'left',
    'percent': 0.98
})

# Swipe Left to Right
sporttab = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, 'text("Sport fragment")')))
time.sleep(2)
driver.execute_script("mobile: swipeGesture", {
    'elementId': sporttab.id,
    'direction': 'right',
    'percent': 0.98
})


