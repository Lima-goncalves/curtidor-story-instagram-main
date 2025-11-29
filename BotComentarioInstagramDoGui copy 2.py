import random
import time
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

    def random_sleep(self, min_seconds=2, max_seconds=5):
        """Aguarda um tempo aleatório entre min_seconds e max_seconds."""
        time.sleep(random.uniform(min_seconds, max_seconds))

    def login(self):
        driver = self.driver
        driver.get("https://www.instagram.com")
        self.random_sleep(5, 10)

        try:
            # Preenche login e senha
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

            print("Login realizado com sucesso!")
            self.random_sleep(5, 10)

            self.curtir_fotos()

        except Exception as e:
            print(f"Erro ao fazer login: {e}")

    def curtir_fotos(self):
        driver = self.driver
        num_curtidas = 0

        while num_curtidas < 30:  # Limite de 30 curtidas antes de uma pausa maior
            # Fazer scroll para baixo para carregar novas postagens
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            self.random_sleep(2, 5)

            try:
                # Encontra todos os botões de curtir visíveis
                like_buttons = driver.find_elements(By.XPATH, "//button[contains(@aria-label, 'Curtir')]")

                for like_button in like_buttons:
                    try:
                        like_button.click()
                        num_curtidas += 1
                        print(f"Foto curtida! Total de curtidas: {num_curtidas}")
                        self.random_sleep(2, 5)  # Espera aleatória entre 2 a 5 segundos

                        # Recarregar a página após 10 curtidas
                        if num_curtidas % 10 == 0:
                            print("Recarregando a página após 10 curtidas.")
                            driver.refresh()
                            self.random_sleep(5, 10)

                        # Fazer uma pausa maior após 30 curtidas
                        if num_curtidas >= 30:
                            pausa_minutos = random.randint(15, 25) * 60
                            print(f"Pausa de {pausa_minutos / 60:.2f} minutos após {num_curtidas} curtidas.")
                            self.random_sleep(pausa_minutos)
                            return  # Finaliza após a pausa

                    except StaleElementReferenceException:
                        print("Erro ao interagir com o botão. Continuando...")

            except NoSuchElementException:
                print("Não foi possível encontrar botões de curtir. Tentando novamente...")
                self.random_sleep(5, 10)

# Inicialização do bot com as credenciais
bot = InstagramBot('seu_username', 'sua_senha')
bot.login()
