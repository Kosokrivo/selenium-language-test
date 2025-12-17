import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

def pytest_addoption(parser):
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Choose language"
    )

@pytest.fixture
def browser(request):
    language = request.config.getoption("language")

    options = Options()
    options.add_experimental_option(
        'prefs', {'intl.accept_languages': language}
    )

    service = Service()  # Selenium сам скачает ChromeDriver
    browser = webdriver.Chrome(service=service, options=options)

    yield browser
    browser.quit()
