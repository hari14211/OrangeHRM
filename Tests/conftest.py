
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core import driver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(params=['chrome'], scope='class')
def init_driver(request):
    if request.param == 'chrome':
        options = Options()
        # options.add_argument('--headless')
        # options.add_argument('--disable-gpu')
        options.add_argument('--incognito')

        web_driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        request.cls.driver = web_driver
        yield web_driver
        web_driver.quit()
