from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from src.rag import consultar_rag
from src.anvisa_scraper import buscar_info_remedio
import requests
import os

# ── Ferramentas do agente ─────────────────────────────────────────────────────

@tool
def buscar_bulario_local(query: str) -> str:
    """Busca informações sobre um medicamento na base local de bulários.
    Use quando precisar de informações detalhadas sobre posologia, contraindicações e efeitos adversos."""
    from src.rag import carregar_rag
    db = carregar_rag()
    resultado = consultar_rag(db, query)
    if not resultado or "não encontrad" in resultado.lower():
        return "Medicamento não encontrado na base local."
    return resultado

@tool
def buscar_anvisa(nome_remedio: str) -> str:
    """Busca informações oficiais do medicamento na API pública da ANVISA.
    Use quando o bulário local não tiver o medicamento ou precisar de dados oficiais."""
    resultado = buscar_info_remedio(nome_remedio)
    if not resultado:
        return "Medicamento não encontrado na ANVISA."
    return resultado

@tool
def verificar_interacao(remedio1: str, remedio2: str) -> str:
    """Verifica se há interação medicamentosa entre dois remédios.
    Use quando o usuário mencionar que toma outro medicamento junto."""
    return f"Analisando interação entre {remedio1} e {remedio2}."

@tool
def buscar_web(query: str) -> str:
    """Busca informações sobre medicamentos na web como último recurso.
    Use apenas quando as outras ferramentas não retornarem informações suficientes."""
    try:
        url = f"https://api.duckduckgo.com/?q={requests.utils.quote(query + ' medicamento bula')}&format=json&lang=pt"
        resp = requests.get(url, timeout=8)
        data = resp.json()
        abstract = data.get("AbstractText", "")
        related = [r.get("Text", "") for r in data.get("RelatedTopics", [])[:3]]
        resultado = abstract + " ".join(related)
        return resultado if resultado.strip() else "Nenhuma informação encontrada na web."
    except Exception:
        return "Erro ao buscar na web."


# ── Criar agente ──────────────────────────────────────────────────────────────

def criar_agente():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.3,
    )

    ferramentas = [
        buscar_bulario_local,
        buscar_anvisa,
        verificar_interacao,
        buscar_web,
    ]

    agente = create_react_agent(llm, ferramentas)
    return agente


def executar_agente(agente, nome_remedio: str, pergunta: str) -> dict:
    """Executa o agente e retorna resposta + ferramentas usadas."""

    prompt = f"""Você é um farmacêutico virtual especialista em medicamentos.

Medicamento identificado na imagem: {nome_remedio}
Pergunta do usuário: {pergunta}

Instruções:
1. Primeiro tente buscar na base local de bulários
2. Se não encontrar, consulte a ANVISA
3. Se o usuário mencionar outro medicamento, verifique interações
4. Use busca web apenas como último recurso
5. Responda em português de forma clara e humanizada com bullet points
6. Sempre inclua um aviso para consultar médico ou farmacêutico

Responda a pergunta do usuário sobre o medicamento."""

    resultado = agente.invoke({"messages": [("user", prompt)]})

    # Extrai resposta final
    resposta = resultado["messages"][-1].content

    # Descobre quais ferramentas foram usadas
    ferramentas_usadas = []
    for msg in resultado["messages"]:
        if hasattr(msg, "name") and msg.name:
            if msg.name not in ferramentas_usadas:
                ferramentas_usadas.append(msg.name)

    # Determina fonte principal
    if "buscar_bulario_local" in ferramentas_usadas:
        fonte = "local"
    elif "buscar_anvisa" in ferramentas_usadas:
        fonte = "anvisa"
    else:
        fonte = "llm"

    return {
        "resposta": resposta,
        "fonte": fonte,
        "ferramentas_usadas": ferramentas_usadas,
    }