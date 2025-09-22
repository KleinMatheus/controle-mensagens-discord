from util import *


navegador = conectar_e_logar()
time.sleep(5)

pasta = "Relatorio_Mensagens"
os.makedirs(pasta, exist_ok=True)

hoje = datetime.now()
inicio_semana = hoje - timedelta(days=hoje.weekday())        
fim_semana = inicio_semana + timedelta(days=4)               

formato = "%d-%m"
inicio_str = inicio_semana.strftime(formato)
fim_str = fim_semana.strftime(formato)

nome_arquivo = f"Relatorio_Mensagens({inicio_str}_{fim_str}).xlsx"
arquivo = os.path.join(pasta, nome_arquivo)

dias = ["Seg", "Ter", "Qua", "Qui", "Sex"]

hoje_idx = datetime.now().weekday()

if hoje_idx > 4:
    print("Hoje não é dia útil (Seg a Sex). O script será finalizado.")
    exit()

col_dia = dias[hoje_idx]

if os.path.exists(arquivo):
    df = pd.read_excel(arquivo)
else:
    df = pd.DataFrame(columns=["Nome"] + dias)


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

    try:
        mensagens=navegador.find_element(By.XPATH, "//div[@class='modInfoItem__96c0b modInfoAction__96c0b'][.//div[text()='Mensagens']]//div[@class='modInfoItemDescription__96c0b']").text
        time.sleep(2)
    except NoSuchElementException:
        mensagens=navegador.find_element(By.XPATH, "//div[@class='modInfoItem__96c0b'][.//div[text()='Mensagens']]//div[@class='modInfoItemDescription__96c0b']").text
        time.sleep(2)
    
    mensagens = mensagens.replace('.', '') 
    mensagens_num = int(mensagens)


    if nome in df["Nome"].values:
        df.loc[df["Nome"] == nome, col_dia] = mensagens_num
    else:
        nova_linha = {c: None for c in df.columns}
        nova_linha["Nome"] = nome
        nova_linha[col_dia] = mensagens_num
        df = pd.concat([df, pd.DataFrame([nova_linha])], ignore_index=True)

    df.to_excel(arquivo, index=False)

    print(f"Atualizado {nome} com {mensagens_num} mensagens em {col_dia}")

    navegador.find_element(By.XPATH, "//div[@data-list-item-id='channels___members-798697718800318484']/..").click()
    time.sleep(2)

print(f"Relatório final atualizado no arquivo: {arquivo}")
