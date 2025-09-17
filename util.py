from venv import logger
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import os, time
import pandas as pd
from datetime import datetime, timedelta

def conectar_e_logar():
    load_dotenv()
    login = os.environ.get("LOGIN")
    senha = os.environ.get("SENHA")

    if login is None or senha is None:
        raise ValueError("LOGIN e SENHA não estão definidos no .env")

    navegador = webdriver.Chrome()
    navegador.get("https://discord.com/login")
    navegador.maximize_window()
    time.sleep(5)

    navegador.find_element("id", "uid_32").send_keys(login)
    navegador.find_element("id", "uid_34").send_keys(senha)

    acessar = navegador.find_element(By.XPATH, "//form//button//div[text()='Entrar']")
    acessar.click()
    time.sleep(3)

    return navegador