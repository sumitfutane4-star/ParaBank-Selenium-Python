import pytest
from utilities.driver_setup import start_driver
import utilities.config as config

@pytest.fixture
def setup():
    driver = start_driver()
    driver.get(config.BASE_URL)
    yield driver
    driver.quit()
