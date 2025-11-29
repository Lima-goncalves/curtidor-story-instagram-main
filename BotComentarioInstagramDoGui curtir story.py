from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options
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

    user_input = driver.find_element(By.NAME, "username")
    pass_input = driver.find_element(By.NAME, "password")

    user_input.send_keys(credentials.username)
    pass_input.send_keys(credentials.password)
    pass_input.send_keys(Keys.ENTER)

    sleep(10)

def coletar_links_posts(qtd=5):
    driver.get(f"https://www.instagram.com/{credentials.username}/")
    sleep(5)
    links = set()
    while len(links) < qtd:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        sleep(3)
        posts = driver.find_elements(By.XPATH, '//a[contains(@href, "/p/")]')
        for post in posts:
            links.add(post.get_attribute('href'))
    return list(links)[:qtd]

def coletar_curtidas(post_url):
    driver.get(post_url)
    sleep(5)
    try:
        curtidas_btn = driver.find_element(By.XPATH, '//span[contains(text(), "curtidas") or contains(text(), "likes")]/ancestor::button')
        curtidas_btn.click()
        sleep(3)

        curtidores = set()
        for _ in range(10):  # rolar várias vezes
            driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.END)
            sleep(1)
        perfis = driver.find_elements(By.XPATH, '//div[@role="dialog"]//a[contains(@href, "/")]')
        for p in perfis:
            href = p.get_attribute("href")
            if href and "instagram.com" in href:
                usuario = href.split("/")[-2]
                curtidores.add(usuario)
        return list(curtidores)
    except:
        return []

def coletar_comentarios():
    try:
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
    resultados = []

    for link in links:
        print(f"⏳ Coletando dados de: {link}")
        curtidores = coletar_curtidas(link)
        for user in curtidores:
            resultados.append([link, "curtida", f"@{user}"])
        comentadores = coletar_comentarios()
        for user in comentadores:
            resultados.append([link, "comentario", f"@{user}"])

    salvar_csv(resultados)
    driver.quit()
    print("✅ Coleta finalizada! Dados salvos em interacoes_instagram.csv")

# 🟢 Executar
run()
