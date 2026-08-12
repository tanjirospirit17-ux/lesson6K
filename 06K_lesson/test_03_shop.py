import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop_purchase():
    driver = webdriver.Firefox()
    try:
        driver.get("https://www.saucedemo.com/")

        wait = WebDriverWait(driver, 10)

        # Авторизация
        user = wait.until(EC.presence_of_element_located(
            (By.ID, "user-name")
        ))
        user.send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Добавление трех товаров в корзину
        wait.until(EC.presence_of_element_located(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )).click()
        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"
        ).click()
        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-onesie"
        ).click()

        # Переход в корзину и оформление заказа
        driver.find_element(By.ID, "shopping_cart_container").click()
        wait.until(EC.presence_of_element_located(
            (By.ID, "checkout")
        )).click()

        # Заполнение формы доставки
        first_name = wait.until(EC.presence_of_element_located(
            (By.ID, "first-name")
        ))
        first_name.send_keys("Иван")
        driver.find_element(By.ID, "last-name").send_keys("Петров")
        driver.find_element(By.ID, "postal-code").send_keys("12345")
        driver.find_element(By.ID, "continue").click()

        # Проверка итоговой суммы
        total_element = wait.until(EC.presence_of_element_located(
            (By.CLASS_NAME, "summary_total_label")
        ))
        total_text = total_element.text

        assert "$58.29" in total_text

    finally:
        driver.quit()