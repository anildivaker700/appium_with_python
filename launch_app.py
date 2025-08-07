from time import sleep

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

# Step 1 : Import Appium Service class
from appium.webdriver.appium_service import AppiumService

# Step 2 : Create object for Appium Service class
appium_service = AppiumService()

# Step 3 : Call Start method by using Appium Service class object
appium_service.start()

# Step 4 : Create "Desired Capabilities"
desired_caps = dict(
    platformName = 'Android',
    deviceName = 'Vivo I2202',
    # platformVersion = '16',
    app = '/Users/sy-user/Downloads/umf_uat_v(4.2.6).apk',
    udid = '13964627280007G',
    automationName = 'UiAutomator2',
    appPackage = 'com.urbanmoney.umforce',
    appActivity = 'com.urbanmoney.umforce.MainActivity',
    noReset = True # by this app data is not deleting and if i will not use any-thing then
    #by default app data will be deleted then it will launch

    # fullReset = True    by this 1st app will uninstall and then it will install 
)

capabilities_option = UiAutomator2Options().load_capabilities(desired_caps)
driver = webdriver.Remote('http://127.0.0.1:4723',options=capabilities_option)

# driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/EnterValue').click()
# driver.find_element(AppiumBy.CLASS_NAME, 'android.widget.EditText').send_keys('Hello Anil Divaker')
# driver.find_element(AppiumBy.ID,'com.code2lead.kwad:id/Btn1').click()


sleep(5)
# Step 5 : Call stop method by using Appium Service class object
appium_service.stop()