from appium import webdriver
from appium.webdriver.common.mobileby import MobileBy
import time

def run():
    try:
        desired_caps = {
            'platformName': 'Android',
            'platformVersion': '10.0',  # Ajuste conforme necessário
            'deviceName': 'emulator-5554',  # Ajuste conforme necessário
            'appPackage': 'com.instagram.android',
            'appActivity': '.activity.MainTabActivity',
            'automationName': 'UiAutomator2'
        }

        print("Tentando conectar ao Appium...")
        # Conectar ao Appium na porta 4723
        driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desired_caps)
        print("Conectado ao Appium com sucesso!")

        # Adicione um pequeno delay para garantir que o aplicativo seja carregado
        time.sleep(10)

        # Teste simples: Verifique se a página inicial do Instagram foi carregada
        try:
            element = driver.find_element(MobileBy.ID, 'com.instagram.android:id/home')
            if element:
                print("Instagram está carregado e funcionando!")
        except Exception as e:
            print(f"Não foi possível encontrar o elemento: {e}")

    except Exception as e:
        print(f"An error occurred: {e}")
        return False
    finally:
        if 'driver' in locals():
            driver.quit()
        return True

# Execute a função
run()
