import appium.options.android
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

desired_caps = dict(
    platformName = 'Android',
    deviceName = 'Vivo I2202',
    udid = '13964627280007G',
    appPackage = 'com.code2lead.kwad',
    appActivity = 'com.code2lead.kwad.MainActivity',
    automationName = 'UiAutomator2',
    app = '/Users/sy-user/Downloads/Android_Demo_App.apk'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://localhost:4723', options=capabilities_option)

driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'text("ENTER SOME VALUE")').click()
