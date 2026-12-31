"""Gera a planilha FICTÍCIA de vendas (data/sales.csv)."""
import numpy as np, pandas as pd

r = np.random.default_rng(42)
produtos = {"Eletrônicos": [("Fone", 150), ("Teclado", 220)], "Casa": [("Luminária", 90), ("Panela", 130)],
            "Moda": [("Camiseta", 60), ("Tênis", 280)]}
linhas = []
for i in range(600):
    cat = str(r.choice(list(produtos)))
    nome, preco = produtos[cat][r.integers(2)]
    linhas.append({"pedido_id": 1000 + i,
                   "data": (pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(r.integers(365)))).strftime("%Y-%m-%d"),
                   "cliente_id": int(r.integers(1, 201)),
                   "cidade": str(r.choice(["São Paulo", "Sorocaba", "Campinas", "Santos", "Curitiba", "Recife", "Belo Horizonte"])),
                   "categoria": cat, "produto": nome, "quantidade": int(r.integers(1, 4)), "preco_unitario": preco,
                   "status": str(r.choice(["Concluído", "concluido", " CONCLUÍDO ", "Cancelado"], p=[.6, .15, .1, .15]))})
df = pd.DataFrame(linhas)
pd.concat([df, df.sample(12, random_state=1)]).to_csv("data/sales.csv", index=False)  # com duplicatas de propósito
