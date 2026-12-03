from .base_page import BasePage
from .locators import ProductPageLocators

class ProductPage(BasePage):
    def add_product_to_basket(self):
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_button.click()

    def should_be_basket_message(self):
        assert self.is_element_present(*ProductPageLocators.SUCCESS_MESSAGE), "Success message is not presented"

    def should_be_cost_message(self):
        assert self.is_element_present(*ProductPageLocators.COST_MESSAGE), "Basket cost message is not presented"

    def should_be_correct_added_item_name(self):
        item_name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
        message_item_name = self.browser.find_element(*ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME).text
        assert item_name == message_item_name, f"Expected item name '{item_name}', got '{message_item_name}'"

    def should_be_correct_basket_cost(self):
        item_cost = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
        basket_cost = self.browser.find_element(*ProductPageLocators.BASKET_TOTAL).text
        assert item_cost == basket_cost, f"Expected basket cost '{item_cost}', got '{basket_cost}'"

