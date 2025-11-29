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

stories_avancados_global = 0  # contador global de avanços
limite_aleatorio = random.randint(50, 200)
stories_curtidos_atuais = 0

def login(driver):
    print("[BOT] Acessando página de login...")
    driver.get("https://www.instagram.com/accounts/login/")
    user_input = WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.NAME, "username")))
    pass_input = driver.find_element(By.NAME, "password")
    user_input.send_keys(credentials.username)
    pass_input.send_keys(credentials.password)
    login_btn = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, '//button[@type="submit"]')))
    login_btn.click()
    print("[BOT] Aguardando 15 segundos após login...")
    time.sleep(random.uniform(20, 20))  # metade do tempo original
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'/')]")))
    print("[BOT] Login concluído.")
    try:
        salvar_info = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Salvar') or contains(text(), 'Agora não')]")
        ))
        salvar_info.click()
        print("[BOT] Tela de 'Salvar informações' clicada.")
        time.sleep(random.uniform(0.7, 1))  # metade do tempo
    except:
        print("[BOT] Tela de 'Salvar informações' não apareceu.")

def visualizar_curtir_stories(driver):
    global contador_total
    global stories_avancados_global
    global limite_aleatorio
    global stories_curtidos_atuais

    if stories_curtidos_atuais == 0:
        print(f"[BOT] Novo ciclo iniciado. Meta de curtidas neste ciclo: {limite_aleatorio}")

    try:
        driver.get("https://www.instagram.com/")
        time.sleep(random.uniform(1.6, 3.1))  # metade
        story_btn = WebDriverWait(driver, 7).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "li._acaz:nth-child(3) > div:nth-child(1)"))
        )
        driver.execute_script("arguments[0].click();", story_btn)
        time.sleep(random.uniform(1.6, 3.1))

        while True:
            try:
                WebDriverWait(driver, 2).until(
                    EC.presence_of_element_located((By.XPATH, '//svg[@aria-label="Descurtir"]'))
                )
                print("[BOT] Story já curtido. Pulando para o próximo.")
            except:
                try:
                    like_button = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, "span.x13fj5qh > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > span:nth-child(1) > svg:nth-child(1)"))
                    )
                    like_button.click()
                    stories_curtidos_atuais += 1
                    contador_total += 1
                    print(f"[BOT] Curtido com sucesso. Ciclo: {stories_curtidos_atuais} | Total: {contador_total}")
                    time.sleep(0.10)  # metade
                except Exception as e:
                    print(f"[BOT] ⚠️ Erro ao curtir: {e}")
                    traceback.print_exc()

            for _ in range(1):
                try:
                    avancar_btn = WebDriverWait(driver, 2).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, "div.x67bb7w:nth-child(2) > div:nth-child(1) > div:nth-child(1) > svg:nth-child(1) > path:nth-child(2)"))
                    )
                    avancar_btn.click()
                    stories_avancados_global += 1
                    print("[BOT] Avançando story.")
                    time.sleep(0)  # já era zero
                except:
                    print("[BOT] Fim dos stories.")
                    return

            if stories_curtidos_atuais >= limite_aleatorio:
                pausa = random.uniform(250, 600)  # metade da pausa
                print(f"[BOT] ⏳ Pausa de {pausa/60:.2f} minutos antes do próximo ciclo...")
                driver.get("https://www.instagram.com/")
                time.sleep(pausa)

                if contador_total >= 1200:
                    pausa_extra = random.uniform(2500, 4000)
                    print(f"[BOT] 🧯 Total de 1200 curtidas. Pausa extra de {pausa_extra/3600:.2f} horas. Reiniciando contagem...")
                    
                    contador_total = 0
                elif contador_total >= 1000:
                    pausa_extra = random.uniform(3600, 4500)
                    print(f"[BOT] ⏳ Total de 1000 curtidas. Pausa extra de {pausa_extra/3600:.2f} horas.")
                    
                elif contador_total >= 800:
                    pausa_extra = random.uniform(750, 1500)
                    print(f"[BOT] ⏳ Total de 800 curtidas. Pausa extra de {pausa_extra/3600:.2f} horas.")
                   

                limite_aleatorio = random.randint(50, 200)
                stories_curtidos_atuais = 0
                print(f"[BOT] Reiniciando ciclo com nova meta de {limite_aleatorio} curtidas.")
                continue

            if stories_avancados_global % 60 == 0:
                print("[BOT] ✅ 60 avanços completados. Recarregando a página...")
                driver.get("https://www.instagram.com/")
                time.sleep(0.5)  # metade

    except Exception as e:
        print(f"[BOT] Erro ao acessar stories: {e}")
        traceback.print_exc()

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
