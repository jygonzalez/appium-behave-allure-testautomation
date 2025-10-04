from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def _parse_locator(self, field_name: str, field_value: str):
        if field_name.endswith("_id"):
            return AppiumBy.ID, field_value
        elif field_name.endswith("_accessibility_id"):
            return AppiumBy.ACCESSIBILITY_ID, field_value
        elif field_name.endswith("_xpath"):
            return AppiumBy.XPATH, field_value
        elif field_name.endswith("_class_name"):
            return AppiumBy.CLASS_NAME, field_value
        elif field_name.endswith("_android_ui_automator"):
            return AppiumBy.ANDROID_UIAUTOMATOR, field_value
        elif field_name.endswith("_ios_predicate"):
            return AppiumBy.IOS_PREDICATE, field_value
        else:
            # default to xpath if unknown
            return AppiumBy.XPATH, field_value

    def _get_locator_from_attr(self, attr_name: str):
        """Retrieve the locator tuple (by, value) from a class attribute."""
        try:
            field_value = getattr(self, attr_name)
        except AttributeError:
            raise AttributeError(f"{attr_name} is not defined on {self.__class__.__name__}")
        return self._parse_locator(attr_name, field_value)


    def find_element(self, attr_name: str, wait_time=30, poll_frequency=5, ignored_exceptions=None):
        by, value = self._get_locator_from_attr(attr_name)
        return WebDriverWait(self.driver, wait_time, poll_frequency, ignored_exceptions).until(
            EC.visibility_of_element_located((by, value))
        )

    def is_displayed(self, attr_name: str, wait_time=3):
        try:
            return self.find_element(attr_name, wait_time).is_displayed()
        except (NoSuchElementException, TimeoutException):
            return False

    def click(self, attr_name: str, wait_time=3):
        element = self.find_element(attr_name, wait_time)
        element.click()

    def send_keys(self, attr_name: str, text, wait_time=3):
        element = self.find_element(attr_name, wait_time)
        element.clear()
        element.send_keys(text)

    def get_text(self, attr_name: str, wait_time=3):
        element = self.find_element(attr_name, wait_time)
        return element.text


    def _get_finger(self):
        return PointerInput("touch", "finger1")

    def tap(self, attr_name: str, wait_time=3):
        element = self.find_element(attr_name, wait_time)
        actions = ActionChains(self.driver)
        finger = self._get_finger()
        actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
        actions.w3c_actions.pointer_action.move_to(element)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.pointer_up()
        actions.perform()

    def long_press(self, attr_name: str, duration=2000, wait_time=3):
        element = self.find_element(attr_name, wait_time)
        actions = ActionChains(self.driver)
        finger = self._get_finger()
        actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
        actions.w3c_actions.pointer_action.move_to(element)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.pause(duration / 1000)
        actions.w3c_actions.pointer_action.pointer_up()
        actions.perform()

    def swipe(self, start_pos: tuple[int, int], end_pos: tuple[int, int], duration=800):
        start_x, start_y = start_pos
        end_x, end_y = end_pos
        actions = ActionChains(self.driver)
        finger = self._get_finger()
        actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
        actions.w3c_actions.pointer_action.move_to_location(start_x, start_y)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.pause(duration / 1000)
        actions.w3c_actions.pointer_action.move_to_location(end_x, end_y)
        actions.w3c_actions.pointer_action.pointer_up()
        actions.perform()

    def scroll_to_element(self, attr_name: str, max_swipes=5, direction="down"):
        for _ in range(max_swipes):
            try:
                element = self.find_element(attr_name, wait_time=2)
                if element.is_displayed():
                    return element
            except (TimeoutException, NoSuchElementException):
                if direction == "down":
                    self.swipe((500, 1500), (500, 500))  # swipe up → scroll down
                else:
                    self.swipe((500, 500), (500, 1500))  # swipe down → scroll up
        raise NoSuchElementException(f"Element not found: {attr_name}")

    def drag_and_drop(self, source_attr: str, target_attr: str):
        source = self.find_element(source_attr)
        target = self.find_element(target_attr)
        actions = ActionChains(self.driver)
        finger = self._get_finger()
        actions.w3c_actions = ActionBuilder(self.driver, mouse=finger)
        actions.w3c_actions.pointer_action.move_to(source)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.move_to(target)
        actions.w3c_actions.pointer_action.pointer_up()
        actions.perform()
