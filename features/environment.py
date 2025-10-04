import allure
from appium import webdriver
from appium.options.android import UiAutomator2Options
from allure_commons.types import AttachmentType
from utilities import ConfigReader


def before_scenario(context, scenario):
    platform_name = ConfigReader.read_config("device", "platform_name")
    platform_version = ConfigReader.read_config("device", "platform_version")
    device_name = ConfigReader.read_config("device", "name")
    app_location = ConfigReader.read_config("app", "location")
    automation_name = ConfigReader.read_config("appium", "automation_engine_name")

    options = get_automator(automation_name)
    options.set_capability("platformName", platform_name)
    options.set_capability("platformVersion", platform_version)
    options.set_capability("deviceName", device_name)
    options.set_capability("app", app_location)
    options.set_capability("automationName", automation_name)

    url = ConfigReader.read_config("appium", "server_url")
    context.driver = webdriver.Remote(command_executor=url, options=options)
    context.driver.implicitly_wait(30)


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()


def get_automator(automation_name: str):
    if automation_name == "UiAutomator2":
        return UiAutomator2Options()
    # TODO: Add more automation options to the factory methoed (e.g., XCUITest)
    return None


def after_step(context, step):
    if step.status == "failed" and hasattr(context, "driver"):
        allure.attach(
            context.driver.get_screenshot_as_png(),
            name=f"{step.name}_failed",
            attachment_type=AttachmentType.PNG
        )
