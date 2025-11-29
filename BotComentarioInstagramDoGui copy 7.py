from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
import time
import random
import credentials
import traceback

contador_total = 0  # contador persistente entre ciclos

def login(driver):
    print("[BOT] Acessando página de login...")
    driver.get("https://www.instagram.com/accounts/login/")
    user_input = WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.NAME, "username")))
    pass_input = driver.find_element(By.NAME, "password")
    user_input.send_keys(credentials.username)
    pass_input.send_keys(credentials.password)
    login_btn = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, '//button[@type="submit"]')))
    login_btn.click()
    print("[BOT] Aguardando 30 segundos após login...")
    time.sleep(random.uniform(28 / 2, 36 / 2))
    WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'/')]")))
    print("[BOT] Login concluído.")
    try:
        salvar_info = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Salvar') or contains(text(), 'Agora não')]"))
        )
        salvar_info.click()
        print("[BOT] Tela de 'Salvar informações' clicada.")
        time.sleep(random.uniform(3 / 2, 4 / 2))
    except:
        print("[BOT] Tela de 'Salvar informações' não apareceu.")

def visualizar_curtir_stories(driver):
    global contador_total
    stories_curtidos = 0
    limite_aleatorio = random.randint(50, 200)
    print(f"[BOT] Novo ciclo iniciado. Meta de curtidas neste ciclo: {limite_aleatorio}")

    while True:
        try:
            driver.get("https://www.instagram.com/")
            time.sleep(random.uniform(6.5 / 2, 12.5 / 2))
            story_btn = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".xpvbz4a > div:nth-child(1) > ul:nth-child(1) > li:nth-child(3) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > canvas:nth-child(1)"))
            )
            driver.execute_script("arguments[0].click();", story_btn)
            time.sleep(random.uniform(6.5 / 2, 12.5 / 2))

            while True:
                try:
                    WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, '//svg[@aria-label="Descurtir"]'))
                    )
                    print("[BOT] Story já curtido. Pulando para o próximo.")
                except:
                    try:
                        like_button = WebDriverWait(driver, 10).until(
                            EC.element_to_be_clickable((By.CSS_SELECTOR, "span.x1i64zmx > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > span:nth-child(1) > svg:nth-child(1)"))
                        )
                        like_button.click()
                        stories_curtidos += 1
                        try:
                            avancar_btn = WebDriverWait(driver, 5).until(
                                EC.presence_of_element_located((By.CSS_SELECTOR, ".x1e6iuza > div:nth-child(1) > div:nth-child(1) > svg:nth-child(1)"))
                            )
                            avancar_btn.click()
                            print("[BOT] Avançando story imediatamente após curtir.")
                        except:
                            print("[BOT] Não foi possível avançar story após curtir.")
                        contador_total += 1
                        print(f"[BOT] Curtido com sucesso. Ciclo: {stories_curtidos} | Total: {contador_total}")
                        time.sleep(random.uniform(1 , 1 ))

                        

                        if stories_curtidos >= limite_aleatorio:
                            pausa = random.uniform(500, 1200)  # 20 a 30 minutos
                            print(f"[BOT] ⏳ Pausa de {pausa/60:.2f} minutos antes do próximo ciclo...")
                            driver.get("https://www.instagram.com/")
                            time.sleep(pausa)

                            if contador_total >= 1200:
                                pausa_extra = random.uniform(5000, 8000)  # 3h a 3h30min
                                print(f"[BOT] 🧯 Total de 1000 curtidas. Pausa extra de {pausa_extra/3600:.2f} horas. Reiniciando contagem...")
                                driver.get("https://www.instagram.com/")
                                time.sleep(pausa_extra)
                                contador_total = 0
                            elif contador_total >= 1000:
                                pausa_extra = random.uniform(7200, 9000)  # 2h a 3h
                                print(f"[BOT] ⏳ Total de 600 curtidas. Pausa extra de {pausa_extra/3600:.2f} horas.")
                                driver.get("https://www.instagram.com/")
                                time.sleep(pausa_extra)
                            elif contador_total >= 800:
                                pausa_extra = random.uniform(1500,3000 )  # 1h a 2h
                                print(f"[BOT] ⏳ Total de 300 curtidas. Pausa extra de {pausa_extra/3600:.2f} horas.")
                                driver.get("https://www.instagram.com/")
                                time.sleep(pausa_extra)

                            return
                    except Exception as e:
                        print(f"[BOT] ⚠️ Erro ao curtir: {e}")
                        traceback.print_exc()

                try:
                    avancar_btn = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, ".x1e6iuza > div:nth-child(1) > div:nth-child(1) > svg:nth-child(1) > path:nth-child(2)"))
                    )
                    avancar_btn.click()
                    print("[BOT] Avançando story.")
                    
                except:
                    print("[BOT] Fim dos stories.")
                    break
                try:
                    avancar_btn = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, ".x1e6iuza > div:nth-child(1) > div:nth-child(1) > svg:nth-child(1) > path:nth-child(2)"))
                    )
                    avancar_btn.click()
                    print("[BOT] Avançando story.")
                   
                except:
                    print("[BOT] Fim dos stories.")
                    break
                try:
                    avancar_btn = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, ".x1e6iuza > div:nth-child(1) > div:nth-child(1) > svg:nth-child(1) > path:nth-child(2)"))
                    )
                    avancar_btn.click()
                    print("[BOT] Avançando story.")
                    time.sleep(random.uniform(1, 1))
                except:
                    print("[BOT] Fim dos stories.")
                    break
        except Exception as e:
            print(f"[BOT] Erro ao acessar stories: {e}")
            traceback.print_exc()

        time.sleep(random.uniform(1, 1))

def main():
    options = webdriver.FirefoxOptions()
    options.add_argument("--width=800")
    options.add_argument("--height=600")
    service = Service(executable_path="./geckodriver.exe")
    driver = webdriver.Firefox(service=service, options=options)

    try:
        login(driver)
        while True:
            visualizar_curtir_stories(driver)
    except Exception as e:
        print(f"[BOT] ERRO GERAL: {e}")
        traceback.print_exc()
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
