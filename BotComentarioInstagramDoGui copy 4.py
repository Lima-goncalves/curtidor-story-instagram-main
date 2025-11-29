
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
import time
import random
import credentials
import traceback


def login(driver):
    print("[BOT] Acessando página de login...")
    driver.get("https://www.instagram.com/accounts/login/")

    print("[BOT] Aguardando campos de login...")
    user_input = WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )
    pass_input = driver.find_element(By.NAME, "password")

    user_input.send_keys(credentials.username)
    pass_input.send_keys(credentials.password)

    print("[BOT] Enviando formulário de login...")
    login_btn = WebDriverWait(driver, 30).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@type="submit"]'))
    )
    login_btn.click()

    print("[BOT] Aguardando 30 segundos após login...")
    time.sleep(random.uniform(28, 36))  # pausa pós-login

    print("[BOT] Aguardando confirmação de login...")
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'/')]"))
    )
    print("[BOT] Login concluído.")

    try:
        print("[BOT] Verificando se existe tela de 'Salvar informações'...")
        salvar_info = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Salvar') or contains(text(), 'Agora não')]"))
        )
        driver.execute_script("arguments[0].scrollIntoView();", salvar_info)
        time.sleep(random.uniform(2, 3))
        salvar_info.click()
        print("[BOT] Tela de 'Salvar informações' clicada.")
        time.sleep(random.uniform(3, 4))
    except:
        print("[BOT] Tela de 'Salvar informações' não apareceu.")


def visualizar_curtir_stories(driver):
    stories_curtidos = 0

    while True:
        try:
            print("[BOT] Acessando página inicial...")
            driver.get("https://www.instagram.com/")
            time.sleep(random.uniform(6.5, 12.5))  # pausa para carregar página/story

            print("[BOT] Clicando diretamente no story correto pelo seletor CSS...")
            story_btn = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".xpyat2d > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > ul:nth-child(1) > li:nth-child(3) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > canvas:nth-child(1)"))
            )
            driver.execute_script("arguments[0].click();", story_btn)
            time.sleep(random.uniform(6.5, 12.5))

            while True:
                try:
                    WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, '//svg[@aria-label="Descurtir"]'))
                    )
                    print("[BOT] Story já curtido. Pulando para o próximo.")
                except:
                    try:
                        print("[BOT] Tentando localizar botão Curtir por seletor CSS direto...")
                        like_button = WebDriverWait(driver, 10).until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, "span.x1i64zmx > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > span:nth-child(1) > svg:nth-child(1)"))
                        )
                        try:
                            like_button.click()
                            print("[BOT] Curtido com sucesso via .click()")
                        except:
                            driver.execute_script("arguments[0].click();", like_button)
                            print("[BOT] Curtido com sucesso via JavaScript.")

                        stories_curtidos += 1
                        print(f"[BOT] Stories curtidos até agora: {stories_curtidos}")
                        time.sleep(random.uniform(3.5, 6.8))  # pausa entre curtidas

                        if stories_curtidos % 100 == 0:
                            pausa = random.uniform(1200, 1500)
                            print(f"[BOT] ⏳ Atingido 100 curtidas. Recarregando página e pausando por {pausa / 60:.2f} minutos.")
                            driver.get("https://www.instagram.com/")
                            time.sleep(pausa)
                            break
                    except Exception as e:
                        print(f"[BOT] ⚠️ Botão Curtir não encontrado ou erro ao clicar: {e}")
                        traceback.print_exc()

                try:
                    print("[BOT] Tentando localizar botão Avançar por seletor CSS...")
                    avancar_btn = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, ".x1e6iuza > div:nth-child(1) > div:nth-child(1) > svg:nth-child(1)"))
                    )
                    try:
                        avancar_btn.click()
                        print("[BOT] Avançado com .click()")
                    except:
                        driver.execute_script("arguments[0].click();", avancar_btn)
                        print("[BOT] Avançado com JavaScript.")
                    time.sleep(random.uniform(1.8, 3.3))  # pausa ao avançar
                except:
                    print("[BOT] Fim dos stories ou botão de avançar ausente.")
                    break

        except Exception as e:
            print(f"[BOT] Erro ao tentar iniciar stories: {e}")
            traceback.print_exc()

        espera = random.uniform(3.5, 6.0)  # pausa curta ao reiniciar
        print(f"[BOT] Aguardando {espera:.2f} segundos antes de reiniciar...")
        time.sleep(espera)


def main():
    options = webdriver.FirefoxOptions()
    options.add_argument("--width=800")
    options.add_argument("--height=600")

    service = Service(executable_path="./geckodriver.exe")
    driver = webdriver.Firefox(service=service, options=options)

    try:
        login(driver)
        visualizar_curtir_stories(driver)
    except Exception as e:
        print(f"[BOT] ERRO GERAL: {e}")
        traceback.print_exc()
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
