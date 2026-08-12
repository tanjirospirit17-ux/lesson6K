import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_validation():
    # Для Windows используем Edge
    driver = webdriver.Edge()
    # Если у вас macOS, закомментируйте Edge и раскомментируйте Safari:
    # driver = webdriver.Safari()

    try:
        url = (
            "https://bonigarcia.dev/"
            "selenium-webdriver-java/data-types.html"
        )
        driver.get(url)

        wait = WebDriverWait(driver, 10)

        # Заполнение формы
        first_name = wait.until(EC.presence_of_element_located(
            (By.ID, "first-name")
        ))
        first_name.send_keys("Иван")
        driver.find_element(By.ID, "last-name").send_keys("Петров")
        driver.find_element(By.ID, "address").send_keys("Ленина, 55-3")
        driver.find_element(By.ID, "e-mail").send_keys("test@skypro.com")
        driver.find_element(By.ID, "phone").send_keys("+7985899998787")
        # Поле Zip code намеренно оставляем пустым
        driver.find_element(By.ID, "city").send_keys("Москва")
        driver.find_element(By.ID, "country").send_keys("Россия")
        driver.find_element(By.ID, "job").send_keys("QA")
        driver.find_element(By.ID, "company").send_keys("SkyPro")

        driver.find_element(By.TAG_NAME, "button").click()

        # Ожидание применения стилей валидации после клика
        wait.until(EC.presence_of_element_located((By.ID, "zip-code")))

        # Проверка Zip code (должен быть красным / класс is-invalid)
        zip_code = driver.find_element(By.ID, "zip-code")
        assert "is-invalid" in zip_code.get_attribute("class")

        # Проверка остальных полей (должны быть зелеными / класс is-valid)
        valid_ids = [
            "first-name", "last-name", "address", "e-mail",
            "phone", "city", "country", "job", "company"
        ]
        for field_id in valid_ids:
            field = driver.find_element(By.ID, field_id)
            assert "is-valid" in field.get_attribute("class")

    finally:
        driver.quit()