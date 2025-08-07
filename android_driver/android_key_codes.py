import time

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

desired_caps = dict(
    platformName="Android",
    appPackage='com.code2lead.kwad',
    appActivity='.MainActivity',
    app='/Users/sy-user/Downloads/Android_Demo_App.apk',
    automationName='UiAutomator2',
    uuid='13964627280007G'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://localhost:4723',options=capabilities_option)

ele_id = driver.find_element(AppiumBy.ID, "com.code2lead.kwad:id/EnterValue")
ele_id.click()

time.sleep(2)

ele_classname = driver.find_element(AppiumBy.CLASS_NAME, "android.widget.EditText")
ele_classname.send_keys("Skill2Lead")
ele_classname.click()

driver.press_keycode(67) #by this code (67) we can delete 1 alphabet from the last(work ad backspace)
time.sleep(2)
driver.press_keycode(67)

time.sleep(2)

driver.press_keycode(4) #by this code (4) we can go back (work as back button)
time.sleep(2)
driver.press_keycode(4)