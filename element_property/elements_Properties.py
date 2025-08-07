from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

desired_caps = dict(
    platformName='Android',
    appPackage='com.code2lead.kwad',
    appActivity='.MainActivity',
    app='/Users/sy-user/Downloads/Android_Demo_App.apk',
    automationName='UiAutomator2',
    uuid='13964627280007G'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://localhost:4723',options=capabilities_option)

element = driver.find_element(AppiumBy.ID,"com.code2lead.kwad:id/EnterValue")
print("Is Displayed : ",element.is_displayed())
print("Is Enabled : ",element.is_enabled())
print("Is selected : ",element.is_selected())
print("Size : ",element.size)
print("Location : ",element.location)