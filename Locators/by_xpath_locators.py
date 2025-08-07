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

# xpath ----- "//tag name(@attribute='value')"
ele_xpath = driver.find_element(AppiumBy.XPATH,
                                '//android.widget.Button[@content-desc="Btn1"]')  # By using xpath and Content-des
# ele_xpath = driver.find_element(AppiumBy.XPATH,'//android.widget.Button[@resource-id="com.code2lead.kwad:id/EnterValue"]') #Xpath and Resource-id
# ele_xpath = driver.find_element(AppiumBy.XPATH,'//android.widget.Button[@text="ENTER SOME VALUE"]')  #Xpath and text
# ele_xpath = driver.find_element(AppiumBy.XPATH,'//android.widget.Button[3]') xpath and Index value
ele_xpath.click()

time.sleep(2)

ele_xpath2 = driver.find_element(AppiumBy.XPATH, '//android.widget.EditText') #xpath by class
ele_xpath2.send_keys("Skill2lead.com")

time.sleep(2)
