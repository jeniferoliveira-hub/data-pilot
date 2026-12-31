import os
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
import agente, dados

load_dotenv()
st.set_page_config(page_title="Data Pilot", layout="wide")
if not os.path.exists("data/sales_clean.csv"):
    dados.preparar()
df = dados.carregar()

def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

menu = st.sidebar.radio("Menu", ["Painel", "Conversa"])
st.title("Data Pilot")
st.caption("Dados fictícios de uma loja, 2025.")

if menu == "Painel":
    escolha = st.sidebar.selectbox("Categoria", ["Todas"] + sorted(df["categoria"].unique()))
    cat = None if escolha == "Todas" else escolha
    r = dados.resumo(df, cat)
    c = st.columns(3)
    c[0].metric("Receita total", reais(r["receita_total"]))
    c[1].metric("Pedidos concluídos", r["pedidos"])
    c[2].metric("Ticket médio", reais(r["ticket_medio"]))
    c = st.columns(3)
    c[0].metric("Clientes únicos", r["clientes_unicos"])
    c[1].metric("Taxa de cancelamento", f"{r['taxa_cancelamento_pct']}%".replace(".", ","))
    m = dados.receita_mensal(df, cat)
    st.plotly_chart(px.line(x=list(m), y=list(m.values()), markers=True, title="Receita por mês",
                            labels={"x": "Mês", "y": "Receita (R$)"}).update_xaxes(type="category"))
    t = dados.top_cidades(df, cat)
    st.plotly_chart(px.bar(x=list(t), y=list(t.values()), title="Top 5 cidades",
                           labels={"x": "Cidade", "y": "Receita (R$)"}))
else:
    pergunta = st.chat_input("Ex.: quais as 3 cidades que mais vendem?")
    if pergunta:
        st.chat_message("user").write(pergunta)
        if not os.getenv("OPENROUTER_API_KEY"):
            st.error("Coloque sua chave no arquivo .env (veja o README).")
        else:
            try:
                with st.spinner("Consultando..."):
                    resposta = agente.perguntar(df, pergunta)
                st.chat_message("assistant").write(resposta.replace("$", "\\$"))
            except Exception:
                st.error("O modelo gratuito falhou agora (limite ou instabilidade). Tente de novo.")
