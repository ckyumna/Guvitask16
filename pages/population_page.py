from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class PopulationPage(BasePage):

    population_count = (
        By.XPATH,
        "//div[@class='counter-ticker is-size-2-mobile']"
    )

    def get_population(self):

        population = self.wait_for_element(
            self.population_count
        ).text

        return population