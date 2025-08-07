from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import ElementNotVisibleException, ElementNotSelectableException, NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC

from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.wait import WebDriverWait

desired_caps = dict(
    platformName='Android',
    deviceName='Vivo I2202',
    appPackage='com.code2lead.kwad',
    appActivity='com.code2lead.kwad.MainActivity',
    udit='13964627280007G',
    app='/Users/sy-user/Downloads/Android_Demo_App.apk',
    automationName='UiAutomator2'
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://127.0.0.1:4723',options=capabilities_option)

#list of Selenium Exceptions
#https://www.selenium.dev/selenium/docs/api/py/common/selenium.common.exceptions.html

wait = WebDriverWait(driver,25,poll_frequency=1,ignored_exceptions=[ElementNotVisibleException,
                                                                    ElementNotSelectableException,NoSuchElementException])

ele = wait.until(EC.element_to_be_clickable((AppiumBy.ID,"com.code2lead.kwad:id/EnterValue")))
ele.click()

ele = wait.until(EC.visibility_of_element_located((AppiumBy.ID, "com.code2lead.kwad:id/Et1")))
ele.send_keys("testing")

ele =wait.until(EC.element_to_be_clickable((AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.code2lead.kwad:id/Btn1"]')))
ele.click()