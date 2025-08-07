from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

desired_caps = dict(
    platformName='Android',
    deviceName='Vivo I2202',
    udit = '13964627280007G',
    app = '/Users/sy-user/Downloads/Android_Demo_App.apk',
    appPackage = 'com.code2lead.kwad',
    appActivity = 'com.code2lead.kwad.MainActivity',
    automationName = 'UiAutomator2'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://127.0.0.1:4723',options=capabilities_option)

driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,'UiSelector().description("Btn3")').click()