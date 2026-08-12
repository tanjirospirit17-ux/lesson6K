import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_slow_calculator():
    driver = webdriver.Chrome()
    try:
        url = (
            "https://bonigarcia.dev/"
            "selenium-webdriver-java/slow-calculator.html"
        )
        driver.get(url)

        wait = WebDriverWait(driver, 10)

        # Установка задержки в 45 секунд
        delay_input = wait.until(EC.presence_of_element_located(
            (By.ID, "delay")
        ))
        delay_input.clear()
        delay_input.send_keys("45")

        # Нажатие кнопок калькулятора
        driver.find_element(By.ID, "btn7").click()
        driver.find_element(By.ID, "btnPlus").click()
        driver.find_element(By.ID, "btn8").click()
        driver.find_element(By.ID, "btnEquals").click()

        # Ожидание результата (45 секунд + небольшой запас)
        long_wait = WebDriverWait(driver, 50)
        result = long_wait.until(
            EC.text_to_be_present_in_element((By.ID, "output"), "15")
        )
        assert result

    finally:
        driver.quit()