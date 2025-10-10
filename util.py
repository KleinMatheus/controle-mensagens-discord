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
    
    navegador = webdriver.Chrome()
    navegador.get("https://discord.com/login")
    navegador.maximize_window()    
    try:
        WebDriverWait(navegador, 200).until(
            EC.presence_of_element_located((By.XPATH, "//div[@class='itemsContainer_ef3116']//div[@aria-label='Servidores']//div[@data-list-item-id='guildsnav___798697718800318484']")))
        print("Login bem-sucedido!")
    except Exception as e:
        print("Erro ao fazer login ou localizar o elemento:", str(e))
        logger.error(f"Erro ao fazer login ou localizar o elemento: {str(e)}")

    return navegador