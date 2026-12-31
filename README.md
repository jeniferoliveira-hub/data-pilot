# Data Pilot

Painel de vendas em Python que responde perguntas em português. **O Python calcula, a IA só explica.**

## Sobre este projeto

Desafio de Projeto da DIO, feito a partir do enunciado, com apoio de IA (Claude) no código e no texto. O repositório base do Expert não foi usado, porque não localizei o link. Os dados são **fictícios**, criados por `gerar_dados.py`.

## Como rodar

Precisa de Python 3.10 ou mais novo.

1. `pip install -r requirements.txt`
2. Copie `.env.example` para `.env` e coloque sua chave do [OpenRouter](https://openrouter.ai).
3. `python -m streamlit run app.py`

## Dados

`data/sales.csv` é a planilha bruta. `dados.py` converte datas, padroniza o status, remove duplicados, cria a receita e salva `data/sales_clean.csv` com `;` e vírgula decimal.

## Ferramentas do chat

| Ferramenta | O que responde |
|---|---|
| `resumo` | Receita, pedidos, ticket médio, clientes e cancelamento |
| `receita_mensal` | Receita por mês |
| `top_cidades` | Cidades que mais vendem (quantidade escolhida na pergunta) |

Todas aceitam filtro por categoria.

## Melhoria escolhida

Gráfico das 5 cidades que mais vendem e a ferramenta `top_cidades` no chat.

## Prints

Painel:

![Painel](prints/painel.png)

Conversa: receita e ticket médio.

![Conversa sobre receita](prints/conversa.png)

Conversa: cidades que mais vendem.

![Conversa sobre cidades](prints/conversa2.png)

## Rodar no Google Colab

Abra `rodar_no_colab.ipynb` no Colab, envie o projeto compactado como `data-pilot.zip` e informe a chave quando for pedida.
