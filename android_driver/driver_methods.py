from appium import webdriver
from appium.options.android import UiAutomator2Options

desired_caps = dict(
    platformName='Android',
    appPackage='com.code2lead.kwad',
    appActivity='.MainActivity',
    app='/Users/sy-user/Downloads/Android_Demo_App.apk',
    automationName='UiAutomator2',
    uuid='13964627280007G'
)
capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://127.0.0.1:4723',options=capabilities_option)

print("devise is on or off",driver.is_locked())
print("what is App activity",driver.current_activity)
print("what is App package",driver.current_activity_package)
print("current content",driver.current_context)
print("current orientation",driver.current_orientation)

