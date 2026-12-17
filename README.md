# Controle de Mensagens do Discord

Script em Python e Selenium que consulta a contagem de mensagens dos membros de um servidor, pela Visão de Moderador, e registra os valores em uma planilha semanal.

> **Aviso:** os Termos de Serviço do Discord proíbem automatizar contas de usuário. Usar este script pode levar à suspensão da conta.

## Como funciona

1. Abre o Chrome na tela de login do Discord e aguarda até 200 segundos pelo login manual.
2. Acessa a lista de membros do servidor e aplica um filtro.
3. Para cada membro, abre a Visão de Moderador e lê o total de mensagens exibido.
4. Grava o valor na coluna do dia, de segunda a sexta.

A planilha é salva em `Relatorio_Mensagens/Relatorio_Mensagens(DD-MM_DD-MM).xlsx`:

| Nome | Seg | Ter | Qua | Qui | Sex |
|---|---|---|---|---|---|
| usuario_exemplo | 120 | 134 | | | |

Cada coluna guarda o número exibido no momento da execução, e não a diferença em relação ao dia anterior.

## Requisitos

- Python 3.10 ou superior
- Google Chrome
- Conta com permissão de moderação no servidor
- Discord em português (o script procura o texto "Mensagens")

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Configuração

Os identificadores do servidor e do filtro estão fixos em `util.py` e `Bot_controle_mensagens.py`. Para usar em outro servidor, substitua-os.

## Uso

```bash
python Bot_controle_mensagens.py
```

Faça o login na janela aberta. Feche a planilha no Excel antes de executar. Aos sábados e domingos o script não registra dados.

## Limitações

- Processa 24 membros. Com menos que isso, termina com erro; com mais, ignora os excedentes.
- Depende de nomes de classes CSS do Discord, que mudam com frequência.
- Usa esperas fixas, então uma conexão lenta pode causar falhas.

## Privacidade

As planilhas contêm nomes de usuários e não devem ser versionadas. A pasta `Relatorio_Mensagens/` já está no `.gitignore`.
