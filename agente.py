"""Chat com ferramentas pelo OpenRouter: a IA escolhe a função, o Python calcula."""
import json, os
import requests
import dados

CAT = {"categoria": {"type": "string", "enum": ["Casa", "Eletrônicos", "Moda"],
                     "description": "Filtra por categoria. Omita para todas."}}

def ferramenta(nome, descricao, extra=None):
    return {"type": "function", "function": {"name": nome, "description": descricao,
            "parameters": {"type": "object", "properties": {**CAT, **(extra or {})}}}}

FERRAMENTAS = [
    ferramenta("resumo", "Receita total, pedidos, ticket médio, clientes únicos e taxa de cancelamento."),
    ferramenta("receita_mensal", "Receita de cada mês. Use para evolução, melhor ou pior mês."),
    ferramenta("top_cidades", "Cidades que mais vendem, por receita.",
               {"n": {"type": "integer", "description": "Quantas cidades (padrão 5)."}}),
]

def executar(df, nome, argumentos):
    funcoes = {"resumo": dados.resumo, "receita_mensal": dados.receita_mensal, "top_cidades": dados.top_cidades}
    if nome not in funcoes:
        return {"erro": "ferramenta desconhecida"}
    try:
        return funcoes[nome](df, **json.loads(argumentos or "{}"))
    except (TypeError, ValueError):
        return {"erro": "argumentos inválidos"}

def chamar_modelo(mensagens):
    r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                      headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"},
                      json={"model": os.getenv("OPENROUTER_MODEL", "openrouter/free"),
                            "messages": mensagens, "tools": FERRAMENTAS}, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]

def perguntar(df, pergunta, modelo=chamar_modelo):
    mensagens = [{"role": "system", "content": "Responda em português. Use sempre as ferramentas para obter números "
                  "e nunca invente nem calcule valores. Os dados são de 2025. Se não houver ferramenta, diga que não sabe."},
                 {"role": "user", "content": pergunta}]
    usou = False
    for _ in range(4):
        msg = modelo(mensagens)
        chamadas = msg.get("tool_calls")
        if not chamadas:
            if not usou:
                return "Não consultei os dados para essa pergunta. Tente perguntar sobre receita, pedidos, meses ou cidades."
            return msg.get("content") or "O modelo não respondeu. Tente de novo."
        mensagens.append(msg)
        for c in chamadas:
            resultado = executar(df, c["function"]["name"], c["function"].get("arguments"))
            usou = True
            mensagens.append({"role": "tool", "tool_call_id": c["id"], "content": json.dumps(resultado, ensure_ascii=False)})
    return "Não consegui concluir. Tente reformular."
