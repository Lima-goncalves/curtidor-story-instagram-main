from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
from selenium.common.exceptions import NoSuchElementException
from time import sleep
import csv
import credentials

# ⚙️ Configurações iniciais
options = Options()
options.add_argument("--width=800")
options.add_argument("--height=800")
driver = webdriver.Firefox(options=options)

def login():
    driver.get("https://www.instagram.com/accounts/login/")
    sleep(5)
    driver.find_element(By.NAME, "username").send_keys(credentials.username)
    driver.find_element(By.NAME, "password").send_keys(credentials.password + Keys.ENTER)
    sleep(10)

def coletar_links_posts(qtd=10):
    driver.get(f"https://www.instagram.com/{credentials.username}/")
    sleep(5)
    links = set()
    while len(links) < qtd:
        posts = driver.find_elements(By.XPATH, '//a[contains(@href, "/p/")]')
        for post in posts:
            try:
                href = post.get_attribute('href')
                if href and href not in links:
                    links.add(href)
            except:
                continue
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        sleep(3)
    return list(links)[:qtd]

def coletar_curtidas(post_url):
    driver.get(post_url)
    sleep(5)
    try:
        # Clica no botão "e outras X pessoas"
        btns = driver.find_elements(By.XPATH, '//a[contains(@href, "/liked_by/")]')
        if not btns:
            btns = driver.find_elements(By.XPATH, '//span[contains(text(), "outras") or contains(text(),"others")]/..')
        if btns:
            btns[0].click()
            sleep(3)
        else:
            return []

        # Scroll dinâmico no modal
        modal = driver.find_element(By.XPATH, '//div[@role="dialog"]//div[contains(@class, "_aano")]')
        curtidores = set()
        last_height = 0

        while True:
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", modal)
            sleep(1.5)
            perfis = driver.find_elements(By.XPATH, '//div[@role="dialog"]//a[contains(@href, "/")]')
            for p in perfis:
                href = p.get_attribute("href")
                if href and "instagram.com" in href:
                    usuario = href.split("/")[-2]
                    curtidores.add(usuario)
            new_height = driver.execute_script("return arguments[0].scrollHeight", modal)
            if new_height == last_height:
                break
            last_height = new_height

        return list(curtidores)

    except Exception as e:
        print(f"Erro ao coletar curtidas de {post_url}: {e}")
        return []

def expandir_comentarios():
    while True:
        try:
            driver.find_element(By.XPATH, '//button[contains(text(),"Ver todos os comentários") or contains(text(),"View all comments")]').click()
            sleep(2)
        except:
            break
    while True:
        try:
            driver.find_element(By.XPATH, '//button[contains(text(),"Ver respostas") or contains(text(),"View replies")]').click()
            sleep(2)
        except:
            break

def coletar_comentarios():
    try:
        expandir_comentarios()
        comentarios = driver.find_elements(By.XPATH, '//ul//a[contains(@href, "/")]')
        usuarios = set()
        for c in comentarios:
            href = c.get_attribute("href")
            if href and "instagram.com" in href:
                usuario = href.split("/")[-2]
                usuarios.add(usuario)
        return list(usuarios)
    except:
        return []

def salvar_csv(dados):
    with open("interacoes_instagram.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Post URL", "Tipo", "Usuario"])
        for item in dados:
            writer.writerow(item)

def run():
    login()
    links = coletar_links_posts(qtd=10)
    resultados = set()

    for link in links:
        print(f"⏳ Coletando dados de: {link}")
        curtidores = coletar_curtidas(link)
        for user in curtidores:
            resultados.add((link, "curtida", f"@{user}"))

        comentadores = coletar_comentarios()
        for user in comentadores:
            resultados.add((link, "comentario", f"@{user}"))

    salvar_csv(list(resultados))
    driver.quit()
    print("✅ Coleta finalizada! Dados salvos em interacoes_instagram.csv")

# 🟢 Executar
run()
