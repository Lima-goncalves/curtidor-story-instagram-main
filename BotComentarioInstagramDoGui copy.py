import random
import time
import credentials
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, NoSuchElementException

class InstagramBot:
    def __init__(self, username, password):
        self.username = username
        self.password = password

        options = Options()
        options.set_preference("intl.accept_languages", "pt,pt-BR")
        options.set_preference("dom.webnotifications.enabled", False)
        
        service = Service(executable_path=r"C:\Users\mrjoh\Desktop\geckodriver.exe")
        self.driver = webdriver.Firefox(service=service, options=options)

        # Lista de URLs de tags para explorar
        self.urls = [
            "https://www.instagram.com/explore/locations/2293421627391497/lah-no-bar/"
        ]
        
        # Conjunto para rastrear fotos já visitadas
        self.visited_photos = set()

    def random_sleep(self, min_seconds=1, max_seconds=1200):
        """Aguarda um tempo aleatório entre min_seconds e max_seconds."""
        time.sleep(random.uniform(min_seconds, max_seconds))

    def capture_screenshot(self, name):
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = f"screenshot_{name}_{timestamp}.png"
        try:
            self.driver.save_screenshot(filename)
            print(f"Captura de tela salva como: {filename}")
        except Exception as e:
            print(f"Erro ao capturar a tela: {e}")

    def login(self):
        driver = self.driver
        driver.get("https://www.instagram.com")
        self.random_sleep(5, 10)

        max_attempts = 20  # Número máximo de tentativas de login
        attempt = 0
        
        while attempt < max_attempts:
            try:
                user_element = driver.find_element(By.XPATH, "//input[@name='username']")
                user_element.clear()
                user_element.send_keys(self.username)
                self.random_sleep(3, 6)

                password_element = driver.find_element(By.XPATH, "//input[@name='password']")
                password_element.clear()
                password_element.send_keys(self.password)
                self.random_sleep(3, 6)
                password_element.send_keys(Keys.RETURN)
                self.random_sleep(10, 20)

                try:
                    salvar_suas_informacoes_de_login = driver.find_element(By.XPATH, "/html/body/div[1]/section/main/div/div/div/div/button")
                    salvar_suas_informacoes_de_login.click()
                    self.random_sleep(3, 6)
                except Exception as e:
                    print(f"Erro ao salvar informações de login: {e}")

                print("Esperando 3 minutos após o login...")
                self.random_sleep(180, 180)

                self.curtir_fotos_no_explorar()
                break

            except Exception as e:
                print(f"Erro ao fazer login: {e}")
                self.capture_screenshot("login_error")
                attempt += 1
                if attempt < max_attempts:
                    print(f"Esperando 1 hora antes de tentar novamente... ({attempt}/{max_attempts})")
                    self.random_sleep(300, 3600)
                else:
                    print("Número máximo de tentativas de login atingido.")

    def curtir_fotos_no_explorar(self):
        driver = self.driver
        num_curtidas = 0
        page = 0  # Inicializa a página

        while True:  # Loop indefinido para continuar curtindo
            url = random.choice(self.urls)  # Seleciona uma URL aleatória
            driver.get(url)
            self.random_sleep(5, 10)
            page += 1  # Incrementa o número da página

            print(f"Iniciando a página {page}...")

            for _ in range(3):
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                self.random_sleep(3, 6)
            
            hrefs = driver.find_elements(By.TAG_NAME, "a")
            pic_hrefs = [elem.get_attribute("href") for elem in hrefs if "/p/" in elem.get_attribute("href")]

            for pic_href in pic_hrefs:
                # Verifica se a foto já foi visitada
                if pic_href in self.visited_photos:
                    print("Foto já visitada. Passando para a próxima foto...")
                    continue

                self.visited_photos.add(pic_href)  # Adiciona a foto ao conjunto de visitadas
                driver.get(pic_href)
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                try:
                    like_button = WebDriverWait(driver, 10).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, ".x1i10hfl.x972fbf.xcfux6l.x1qhh985.xm0m39n.x9f619.xe8uvvx.xdj266r.x11i5rnm.xat24cr.x1mh8g0r.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.x6s0dn4.xjbqb8w.x1ejq31n.xd10rxx.x1sy0etr.x17r0tee.x1ypdohk.x78zum5.xl56j7k.x1y1aw1k.x1sxyh0.xwib8y2.xurb0ha.xcdnw81"))
                    )

                    # Verifica se o botão é "Curtir" ou "Descurtir"
                    if "filled" not in like_button.get_attribute("class"):
                        like_button.click()
                        num_curtidas += 1
                        print(f"Foto curtida! Total de curtidas: {num_curtidas}")
                        self.random_sleep(30, 300)  # Intervalo aleatório entre 30 e 300 segundos
                    else:
                        print("Foto já curtida. Passando para a próxima foto...")

                    # Pausa após 15 fotos curtidas
                    if num_curtidas % 15 == 0:
                        pausa_minutos = random.uniform(900, 1500)  # Pausa aleatória entre 15 e 25 minutos
                        print(f"Pausa de {pausa_minutos/60:.2f} minutos após {num_curtidas} fotos curtidas.")
                        self.random_sleep(pausa_minutos, pausa_minutos)

                    # Pausa após 60 fotos curtidas
                    if num_curtidas % 60 == 0:
                        pausa_horas = random.uniform(300, 600)  # Pausa aleatória entre 1h e 1:30h
                        print(f"Pausa de {pausa_horas/3600:.2f} horas após {num_curtidas} fotos curtidas.")
                        self.random_sleep(pausa_horas, pausa_horas)

                    # Recarregar a página após 10 curtidas
                    if num_curtidas % 10 == 0:
                        print("Recarregando a página de explorar com uma nova URL aleatória...")
                        driver.get(random.choice(self.urls))  # Seleciona uma nova URL aleatória
                        self.random_sleep(5, 10)

                except StaleElementReferenceException:
                    print("Elemento stale. Tentando localizar o botão de curtir novamente...")
                    # Tentar localizar o botão novamente e clicar
                    try:
                        like_button = WebDriverWait(driver, 10).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, ".x1i10hfl.x972fbf.xcfux6l.x1qhh985.xm0m39n.x9f619.xe8uvvx.xdj266r.x11i5rnm.xat24cr.x1mh8g0r.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.x6s0dn4.xjbqb8w.x1ejq31n.xd10rxx.x1sy0etr.x17r0tee.x1ypdohk.x78zum5.xl56j7k.x1y1aw1k.x1sxyh0.xwib8y2.xurb0ha.xcdnw81"))
                        )
                        # Verifica se o botão é "Curtir" ou "Descurtir"
                        if "filled" not in like_button.get_attribute("class"):
                            like_button.click()
                            num_curtidas += 1
                            print(f"Foto curtida! Total de curtidas: {num_curtidas}")
                            self.random_sleep(30, 300)  # Intervalo aleatório entre 30 e 300 segundos
                        else:
                            print("Foto já curtida. Passando para a próxima foto...")
                    except Exception as e:
                        print(f"Erro ao tentar curtir a foto novamente: {e}")
                        self.capture_screenshot("like_retry_error")
                        self.random_sleep(5, 10)
                except Exception as e:
                    print(f"Erro ao curtir a foto: {e}")
                    self.capture_screenshot("like_error")
                    self.random_sleep(5, 10)

            print(f"Esperando 3 minutos antes de continuar a explorar...")
            self.random_sleep(180, 180)

    def close(self):
        self.driver.quit()

if __name__ == "__main__":
    bot = InstagramBot(credentials.username, credentials.password)
    bot.login()
    bot.close()
