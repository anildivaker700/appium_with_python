from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time
from selenium.common import ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from appium.webdriver.common.touch_action import TouchAction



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

ele = wait.until(lambda x: x.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                                          'new UiScrollable(new UiSelector()).scrollIntoView(text("LOGIN"))'))

actions = TouchAction(driver)
# actions.tap(None,700,1990,1)
actions.tap(ele, 940, 2400, 1)
actions.perform()

time.sleep(2)