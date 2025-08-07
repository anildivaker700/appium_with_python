from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

desired_caps = dict(
    deviceName = "Vivo I2202",
    appPackage = "com.code2lead.kwad",
    appActivity = "com.code2lead.kwad.MainActivity",
    automationName = "UiAutomator2",
    app = '/Users/sy-user/Downloads/Android_Demo_App.apk',
    udit='13964627280007G',
    platformName='Android'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://127.0.0.1:4723',options=capabilities_option)


elements = driver.find_elements(AppiumBy.CLASS_NAME,"android.widget.Button")#
for element in elements:
    print(element.text)
for element in elements:
    button = element.text
    if button == "TAB ACTIVITY":
        element.click()
        break

time.sleep(2)