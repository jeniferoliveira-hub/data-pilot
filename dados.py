"""Limpeza e métricas. Todo número do app sai daqui."""
import pandas as pd

def preparar(entrada="data/sales.csv", saida="data/sales_clean.csv"):
    df = pd.read_csv(entrada).drop_duplicates()
    df["data"] = pd.to_datetime(df["data"])
    df["status"] = (df["status"].str.strip().str.lower()
                    .str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii"))
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df.to_csv(saida, sep=";", decimal=",", index=False)

def carregar(caminho="data/sales_clean.csv"):
    return pd.read_csv(caminho, sep=";", decimal=",", parse_dates=["data"])

def concluidos(df, categoria=None):
    if categoria:
        df = df[df["categoria"] == categoria]
    return df[df["status"] == "concluido"]

def resumo(df, categoria=None):
    base = df if not categoria else df[df["categoria"] == categoria]
    ok = concluidos(df, categoria)
    receita, pedidos = float(ok["receita"].sum()), int(ok["pedido_id"].nunique())
    return {"receita_total": round(receita, 2), "pedidos": pedidos,
            "ticket_medio": round(receita / pedidos, 2) if pedidos else 0,
            "clientes_unicos": int(ok["cliente_id"].nunique()),
            "taxa_cancelamento_pct": round(float((base["status"] == "cancelado").mean() * 100), 2) if len(base) else 0}

def receita_mensal(df, categoria=None):
    ok = concluidos(df, categoria)
    return {str(k): round(float(v), 2) for k, v in ok.groupby(ok["data"].dt.to_period("M"))["receita"].sum().items()}

def top_cidades(df, categoria=None, n=5):
    s = concluidos(df, categoria).groupby("cidade")["receita"].sum().nlargest(int(n))
    return {k: round(float(v), 2) for k, v in s.items()}

if __name__ == "__main__":
    preparar()
