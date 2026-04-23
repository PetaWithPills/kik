from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

# Конфигурация устройств (Размеры: Ширина, Высота)
DEVICES = {
    "Desktop": (1920, 1080),
    "Tablet": (768, 1024),
    "Smartphone": (375, 667)
}

URL = "https://github.com"  # Можно заменить на любой другой сайт


def run_test():
    # Настройка драйвера
    options = Options()
    # options.add_argument("--headless")  # Раскомментируй, если не хочешь видеть окно браузера
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    report = []

    try:
        for device, resolution in DEVICES.items():
            print(f"Тестирование устройства: {device} ({resolution[0]}x{resolution[1]})")
            driver.set_window_size(resolution[0], resolution[1])
            driver.get(URL)
            time.sleep(2)  # Ждем прогрузки анимаций

            # 1. Снимаем скриншот для отчета
            screenshot_name = f"screenshot_{device}.png"
            driver.save_screenshot(screenshot_name)

            # 2. Проверка ключевых элементов (например, кнопки регистрации)
            try:
                # На GitHub кнопка регистрации обычно видна всегда или уходит в меню
                button = driver.find_element(By.TAG_NAME, "button")
                status = "Отображается корректно"
            except:
                status = "Ошибка: Элемент не найден или перекрыт"

            report.append(f"- {device}: {status}. Скриншот: {screenshot_name}")

    finally:
        driver.quit()

    # Сохраняем текстовый отчет
    with open("test_report.txt", "w", encoding="utf-8") as f:
        f.write("Отчет по тестированию адаптивности\n")
        f.write("=" * 35 + "\n")
        f.writelines("\n".join(report))

    print("\nТестирование завершено. Отчет сохранен в test_report.txt")


if __name__ == "__main__":
    run_test()