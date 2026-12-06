from .base_page import BasePage
from .locators import ProductPageLocators

class ProductPage(BasePage):
    def add_product_to_basket(self):
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_button.click()

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.ITEM_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.ITEM_COST).text

    def should_be_basket_message(self):
        assert self.is_element_present(*ProductPageLocators.SUCCESS_MESSAGE), "Success message is not presented"

    def should_be_cost_message(self):
        assert self.is_element_present(*ProductPageLocators.COST_MESSAGE), "Basket cost message is not presented"

    def should_be_correct_added_item_name(self, expected_name):
        message_item_name = self.browser.find_element(*ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME).text
        assert expected_name == message_item_name, f"Expected item name '{expected_name}', got '{message_item_name}'"

    def should_be_correct_basket_cost(self, expected_price):
        basket_cost = self.browser.find_element(*ProductPageLocators.BASKET_TOTAL).text
        assert expected_price == basket_cost, f"Expected basket cost '{expected_price}', got '{basket_cost}'"

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"

    def should_be_disappear_success_message(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE),\
            "Success message did not disappear, but should have"
