from features.pages.base_page import BasePage

class ShapesAndLines(BasePage):

    square_button_xpath = '//*[@resource-id="[QA][object selection: quick button 0]"]'
    
    def __init__(self, driver):
        super().__init__(driver)

    def draw_square_at(self, start_pos: tuple[int, int], end_pos: tuple[int, int]):
        self.tap("square_button_xpath")
        self.swipe(start_pos, end_pos)