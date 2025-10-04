from features.pages.base_page import BasePage

class ToolPicker(BasePage):

    shapes_and_lines_accessibility_id = "Shapes and lines"

    def __init__(self, driver):
        super().__init__(driver)

    def tapShapesAndLines(self):
        self.tap("shapes_and_lines_accessibility_id")
