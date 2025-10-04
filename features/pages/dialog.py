from features.pages.base_page import BasePage

class WhatsNew(BasePage):
    name_xpath = '//*[@resource-id="[QA][what is new dialog]"]'
    close_button_xpath = '//*[@resource-id="[QA][what is new dialog: close button]"]'

    def close(self):
        if self.is_displayed("close_button_xpath"):
            self.tap("close_button_xpath")


class Welcome(BasePage):
    name_xpath = '//*[@resource-id="[QA][welcome dialog]"]'
    close_button_xpath = '//*[@resource-id="[QA][welcome dialog: close]"]'

    def close(self):
        if self.is_displayed("close_button_xpath"):
            self.tap("close_button_xpath")
    