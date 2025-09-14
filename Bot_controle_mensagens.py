from util import *

navegador = conectar_e_logar()

pasta = "Relatorio_Mensagens"
os.makedirs(pasta, exist_ok=True)

agora = datetime.now().strftime("%d-%m-%Y_%H-%M")
arquivo = os.path.join(pasta, f"Relatorio_Mensagens_{agora}.xlsx")

resultados = []


time.sleep(3) 
elemento = WebDriverWait(navegador, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[@class='itemsContainer_ef3116']//div[@aria-label='Servidores']//div[@data-list-item-id='guildsnav___798697718800318484']"))
    )
elemento.click()
time.sleep(2)

navegador.find_element(By.XPATH, "//div[@data-list-item-id='channels___members-798697718800318484']/..").click()
time.sleep(2)

navegador.find_element(By.XPATH, "//div[@class='wrapper__3412a select__3f413']").click()
time.sleep(2)

navegador.find_element(By.XPATH, ".//div[@role='option' and text()='100']").click()
time.sleep(2)

navegador.find_element(By.XPATH, "//th[@class='tableHeaderCellContainer__9dd6b mediumCol__71c22']//div[@class='filterIconButton__9dd6b']").click()
time.sleep(2)

navegador.find_element(By.XPATH, "//li[@id='798978602333896725']//div[@class='checkbox_c4538f box_c4538f']").click()
time.sleep(2)

for i in range(1, 25):
    xpath_linha = f'//table//tr[@role="row"][{i}]'
    nome = navegador.find_element(
        By.XPATH,
        f'{xpath_linha}//span[contains(@class,"username__703b9")]'
    ).text
    
    cell = navegador.find_element(By.XPATH, f'{xpath_linha}//div[@class="actionCell__71c22"]')
    
    botoes = cell.find_elements(By.CLASS_NAME, "button__71c22")
    
    tres_pontos = botoes[1]
    tres_pontos.click()
    time.sleep(2)

    navegador.find_element(By.XPATH, "//div[@role='group']//div[@id='user-context-mod-view']").click()
    time.sleep(2)

    mensagens = navegador.find_element(By.XPATH, "//div[@class='modInfoItem__96c0b modInfoAction__96c0b'][.//div[text()='Mensagens']]//div[@class='modInfoItemDescription__96c0b']").text
    time.sleep(2)
    
    resultados.append([nome, mensagens])

    print("Nome:", nome)
    print("Mensagens:", mensagens)
    navegador.find_element(By.XPATH, "//div[@data-list-item-id='channels___members-798697718800318484']/..").click()
    time.sleep(2)
    
    df = pd.DataFrame(resultados, columns=["Nome", "Mensagens"])
    df.to_excel(arquivo, index=False)

