import time

from pages.population_page import PopulationPage
from utilities.logger import Logger


logger = Logger.get_logger()


def test_world_population(setup):

    driver = setup

    population_page = PopulationPage(driver)

    try:

        while True:

            population = (
                population_page.get_population()
            )

            logger.info(
                f"Current Population : {population}"
            )

            print(
                f"Current Population : {population}"
            )

            time.sleep(1)

    except KeyboardInterrupt:

        logger.info("Stopped by User")