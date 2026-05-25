import pytest

from drivers.driver_factory import DriverFactory


@pytest.fixture
def setup():

    driver = DriverFactory.get_driver("chrome")

    driver.get(
        "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"
    )

    yield driver

    DriverFactory.quit_driver()